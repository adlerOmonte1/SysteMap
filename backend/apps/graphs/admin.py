"""
Configuración del panel de administración de Django para la app graphs
TODO en español y GENÉRICO para cualquier tipo de empresa
"""

from django.contrib import admin
from .models import Grafo, Nodo, Conexion


# 🗺️ ADMIN: Grafo
@admin.register(Grafo)
class GrafoAdmin(admin.ModelAdmin):
    """
    Panel de administración para los grafos (blueprints de procesos)
    Aplicable a CUALQUIER tipo de empresa o proceso
    """
    
    # Campos a mostrar en la lista
    list_display = [
        'nombre',
        'empresa',
        'area',
        'tipo_proceso',
        'propietario',
        'version',
        'esta_activo',
        'obtener_cantidad_nodos',
        'obtener_cantidad_conexiones',
        'calcular_salud_proceso',
        'fecha_actualizacion'
    ]
    
    # Filtros en el sidebar
    list_filter = [
        'esta_activo',
        'tipo_proceso',
        'area',
        'fecha_creacion'
    ]
    
    # Buscador
    search_fields = [
        'nombre',
        'descripcion',
        'empresa',
        'area',
        'propietario__username'
    ]
    
    # Campos de solo lectura
    readonly_fields = [
        'fecha_creacion',
        'fecha_actualizacion',
        'obtener_cantidad_nodos',
        'obtener_cantidad_conexiones',
        'calcular_salud_proceso'
    ]
    
    # Organización de campos en el formulario
    fieldsets = (
        ('📋 Información Básica', {
            'fields': (
                'nombre',
                'descripcion',
                'propietario'
            )
        }),
        ('🏢 Organización', {
            'fields': (
                'empresa',
                'area',
                'tipo_proceso'
            )
        }),
        ('⚙️ Configuración', {
            'fields': (
                'version',
                'esta_activo',
                'configuracion_adicional'
            )
        }),
        ('📊 Estadísticas', {
            'fields': (
                'obtener_cantidad_nodos',
                'obtener_cantidad_conexiones',
                'calcular_salud_proceso',
                'fecha_creacion',
                'fecha_actualizacion'
            ),
            'classes': ('collapse',)
        }),
    )
    
    # Ordenamiento por defecto
    ordering = ['-fecha_actualizacion']
    
    # Número de items por página
    list_per_page = 20
    
    # Acciones personalizadas
    actions = ['duplicar_grafo', 'archivar_grafo']
    
    def duplicar_grafo(self, request, queryset):
        """Acción para duplicar grafos seleccionados"""
        for grafo in queryset:
            grafo.pk = None  # Crear copia
            grafo.version += 1
            grafo.nombre = f"{grafo.nombre} (Copia)"
            grafo.save()
        self.message_user(request, f"{queryset.count()} grafo(s) duplicado(s) exitosamente")
    duplicar_grafo.short_description = "Duplicar grafos seleccionados"
    
    def archivar_grafo(self, request, queryset):
        """Acción para archivar grafos"""
        queryset.update(esta_activo=False)
        self.message_user(request, f"{queryset.count()} grafo(s) archivado(s)")
    archivar_grafo.short_description = "Archivar grafos seleccionados"


# 🔵 ADMIN: Nodo
@admin.register(Nodo)
class NodoAdmin(admin.ModelAdmin):
    """
    Panel de administración para los nodos
    Elementos genéricos aplicables a cualquier proceso
    """
    
    list_display = [
        'nombre',
        'tipo_nodo',
        'grafo',
        'capacidad_maxima',
        'estado_actual',
        'nivel_criticidad',
        'unidad_medida',
        'es_cuello_botella',
        'fecha_actualizacion'
    ]
    
    list_filter = [
        'tipo_nodo',
        'nivel_criticidad',
        'grafo__area',
        'fecha_creacion'
    ]
    
    search_fields = [
        'nombre',
        'descripcion',
        'grafo__nombre',
        'unidad_medida'
    ]
    
    readonly_fields = [
        'fecha_creacion',
        'fecha_actualizacion',
        'calcular_factor_limitante',
        'es_cuello_botella'
    ]
    
    fieldsets = (
        ('📋 Información Básica', {
            'fields': (
                'grafo',
                'nombre',
                'tipo_nodo',
                'descripcion'
            )
        }),
        ('🧬 Configuración DNA', {
            'fields': (
                'configuracion_dna',
            ),
            'description': 'Define las reglas y fórmulas específicas de este elemento'
        }),
        ('⚡ Capacidad y Estado', {
            'fields': (
                'capacidad_maxima',
                'estado_actual',
                'unidad_medida',
                'nivel_criticidad',
                'calcular_factor_limitante',
                'es_cuello_botella'
            )
        }),
        ('💰 Costos', {
            'fields': (
                'costo_operacion',
            ),
            'classes': ('collapse',)
        }),
        ('🎨 Visualización', {
            'fields': (
                'posicion_x',
                'posicion_y',
                'color',
                'icono'
            ),
            'classes': ('collapse',)
        }),
        ('📅 Metadata', {
            'fields': (
                'fecha_creacion',
                'fecha_actualizacion'
            ),
            'classes': ('collapse',)
        }),
    )
    
    ordering = ['grafo', 'nombre']
    list_per_page = 30
    
    # Acciones personalizadas
    actions = ['restablecer_capacidad', 'marcar_critico']
    
    def restablecer_capacidad(self, request, queryset):
        """Restablecer todos los nodos al 100% de capacidad"""
        queryset.update(estado_actual=100.0)
        self.message_user(request, f"{queryset.count()} nodo(s) restablecido(s) al 100%")
    restablecer_capacidad.short_description = "Restablecer capacidad al 100por100"
    
    def marcar_critico(self, request, queryset):
        """Marcar nodos como críticos"""
        queryset.update(nivel_criticidad='critica')
        self.message_user(request, f"{queryset.count()} nodo(s) marcado(s) como crítico(s)")
    marcar_critico.short_description = "Marcar como crítico"


# 🔗 ADMIN: Conexion
@admin.register(Conexion)
class ConexionAdmin(admin.ModelAdmin):
    """
    Panel de administración para las conexiones
    Relaciones genéricas entre elementos del proceso
    """
    
    list_display = [
        'obtener_nombre_conexion',
        'grafo',
        'tipo_conexion',
        'peso',
        'factor_conversion',
        'tiempo_transferencia',
        'esta_activa',
        'calcular_flujo',
        'fecha_actualizacion'
    ]
    
    list_filter = [
        'tipo_conexion',
        'esta_activa',
        'grafo__area',
        'fecha_creacion'
    ]
    
    search_fields = [
        'nodo_origen__nombre',
        'nodo_destino__nombre',
        'grafo__nombre',
        'descripcion'
    ]
    
    readonly_fields = [
        'fecha_creacion',
        'fecha_actualizacion',
        'calcular_flujo',
        'validar_condiciones'
    ]
    
    fieldsets = (
        ('🗺️ Grafo', {
            'fields': ('grafo',)
        }),
        ('🔗 Conexión', {
            'fields': (
                'nodo_origen',
                'nodo_destino',
                'tipo_conexion',
                'descripcion'
            )
        }),
        ('⚙️ Parámetros', {
            'fields': (
                'peso',
                'factor_conversion',
                'tiempo_transferencia',
                'esta_activa'
            )
        }),
        ('🎯 Cálculos', {
            'fields': (
                'calcular_flujo',
                'validar_condiciones'
            ),
            'classes': ('collapse',)
        }),
        ('📦 Condiciones y Metadata', {
            'fields': (
                'condiciones_activacion',
                'metadata'
            ),
            'classes': ('collapse',)
        }),
        ('📅 Timestamps', {
            'fields': (
                'fecha_creacion',
                'fecha_actualizacion'
            ),
            'classes': ('collapse',)
        }),
    )
    
    # Método personalizado para mostrar la conexión
    def obtener_nombre_conexion(self, obj):
        """Muestra la conexión de forma legible"""
        return f"{obj.nodo_origen.nombre} → {obj.nodo_destino.nombre}"
    obtener_nombre_conexion.short_description = 'Conexión'
    
    ordering = ['grafo', 'nodo_origen__nombre']
    list_per_page = 30
    
    # Acciones personalizadas
    actions = ['activar_conexiones', 'desactivar_conexiones']
    
    def activar_conexiones(self, request, queryset):
        """Activar conexiones seleccionadas"""
        queryset.update(esta_activa=True)
        self.message_user(request, f"{queryset.count()} conexión(es) activada(s)")
    activar_conexiones.short_description = "Activar conexiones"
    
    def desactivar_conexiones(self, request, queryset):
        """Desactivar conexiones seleccionadas"""
        queryset.update(esta_activa=False)
        self.message_user(request, f"{queryset.count()} conexión(es) desactivada(s)")
    desactivar_conexiones.short_description = "Desactivar conexiones"


# Personalización del sitio de administración
admin.site.site_header = "SysteMap - Panel de Administración"
admin.site.site_title = "SysteMap Admin"
admin.site.index_title = "Gestión de Blueprints de Procesos"