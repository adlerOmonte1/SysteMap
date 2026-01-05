"""
Modelos para la app graphs
Estos modelos representan la estructura del Blueprint Canvas de forma GENÉRICA
para cualquier tipo de empresa o proceso productivo.
"""

from django.db import models
from django.contrib.auth.models import User
import json


# 🗺️ MODELO: Grafo (El Blueprint completo de cualquier proceso)
class Grafo(models.Model):
    """
    Representa un grafo completo (un blueprint de procesos).
    Puede ser usado por CUALQUIER empresa para mapear CUALQUIER proceso:
    - Producción manufacturera
    - Cadena de suministro
    - Flujo de servicios
    - Procesos administrativos
    - Operaciones logísticas
    - etc.
    """
    
    # Información básica
    nombre = models.CharField(
        max_length=200,
        verbose_name="Nombre del Blueprint",
        help_text="Ej: Cadena de Producción Principal, Flujo de Atención al Cliente"
    )
    
    descripcion = models.TextField(
        blank=True,
        null=True,
        verbose_name="Descripción",
        help_text="Descripción detallada del proceso mapeado"
    )
    
    # Relaciones
    propietario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='grafos',
        verbose_name="Propietario",
        help_text="Usuario que creó este blueprint"
    )
    
    # Metadata organizacional (aplicable a cualquier empresa)
    empresa = models.CharField(
        max_length=200,
        blank=True,
        null=True,
        verbose_name="Empresa",
        help_text="Nombre de la organización"
    )
    
    area = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name="Área/Departamento",
        help_text="Ej: Producción, Logística, Ventas, RRHH, IT, etc."
    )
    
    tipo_proceso = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name="Tipo de Proceso",
        help_text="Ej: Productivo, Administrativo, Logístico, Comercial"
    )
    
    # Estado del grafo
    esta_activo = models.BooleanField(
        default=True,
        verbose_name="Activo",
        help_text="Si el blueprint está en uso actualmente"
    )
    
    version = models.IntegerField(
        default=1,
        verbose_name="Versión",
        help_text="Versión del blueprint (para control de cambios)"
    )
    
    # Configuración adicional del proceso (flexible para cualquier industria)
    configuracion_adicional = models.JSONField(
        default=dict,
        blank=True,
        verbose_name="Configuración Adicional",
        help_text="Parámetros específicos del proceso en formato JSON"
    )
    
    # Timestamps (cuándo se creó y modificó)
    fecha_creacion = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de Creación"
    )
    
    fecha_actualizacion = models.DateTimeField(
        auto_now=True,
        verbose_name="Última Modificación"
    )
    
    class Meta:
        verbose_name = "Grafo"
        verbose_name_plural = "Grafos"
        ordering = ['-fecha_actualizacion']
    
    def __str__(self):
        return f"{self.nombre} (v{self.version})"
    
    def obtener_cantidad_nodos(self):
        """Retorna cuántos nodos tiene este grafo"""
        return self.nodos.count()
    
    def obtener_cantidad_conexiones(self):
        """Retorna cuántas conexiones tiene este grafo"""
        return self.conexiones.count()
    
    def calcular_salud_proceso(self):
        """
        Calcula la 'salud' general del proceso (0-100%)
        Basado en el promedio del estado actual de todos los nodos
        """
        nodos = self.nodos.all()
        if not nodos.exists():
            return 100.0
        
        promedio = sum([nodo.estado_actual for nodo in nodos]) / nodos.count()
        return round(promedio, 2)


# 🔵 MODELO: Nodo (Elemento genérico del proceso)
class Nodo(models.Model):
    """
    Representa un nodo individual en el grafo.
    Es GENÉRICO y puede representar cualquier elemento de cualquier proceso:
    - Recursos (materia prima, insumos, capital, datos)
    - Personas (operarios, gerentes, clientes, proveedores)
    - Equipos (máquinas, vehículos, servidores, herramientas)
    - Procesos (tareas, operaciones, actividades)
    - Resultados (productos, servicios, documentos, entregas)
    - Puntos de control (inspecciones, validaciones, aprobaciones)
    """
    
    # Tipos genéricos de nodos (aplicables a CUALQUIER industria)
    TIPOS_NODO = [
        ('recurso', 'Recurso'),                    # Material, dato, capital, tiempo
        ('persona', 'Persona/Rol'),                # Cualquier rol humano
        ('equipo', 'Equipo/Infraestructura'),      # Máquina, herramienta, instalación
        ('proceso', 'Proceso/Actividad'),          # Tarea, operación, actividad
        ('resultado', 'Resultado/Entregable'),     # Output, producto, servicio
        ('control', 'Punto de Control'),           # Inspección, aprobación, validación
        ('decision', 'Punto de Decisión'),         # Bifurcación de proceso
        ('almacen', 'Almacenamiento'),             # Bodega, buffer, base de datos
        ('transporte', 'Transporte/Transferencia'), # Movimiento, envío, comunicación
        ('externo', 'Elemento Externo'),           # Proveedor, cliente, entidad externa
    ]
    
    # Relación con el grafo padre
    grafo = models.ForeignKey(
        Grafo,
        on_delete=models.CASCADE,
        related_name='nodos',
        verbose_name="Grafo"
    )
    
    # Información básica del nodo
    nombre = models.CharField(
        max_length=200,
        verbose_name="Nombre del Nodo",
        help_text="Ej: Operario Turno A, Servidor Principal, Materia Prima X"
    )
    
    tipo_nodo = models.CharField(
        max_length=20,
        choices=TIPOS_NODO,
        verbose_name="Tipo de Nodo"
    )
    
    descripcion = models.TextField(
        blank=True,
        null=True,
        verbose_name="Descripción"
    )
    
    # 🧬 DNA del Nodo (Las reglas matemáticas - GENÉRICAS)
    # Este JSON puede contener CUALQUIER configuración según la industria
    configuracion_dna = models.JSONField(
        default=dict,
        verbose_name="Configuración DNA",
        help_text="""
        Define las reglas y fórmulas del nodo en formato JSON. Ejemplos:
        - Industria: {"horas_trabajo": 8, "eficiencia": 0.9, "costo_hora": 50}
        - Servicios: {"clientes_atendidos_hora": 10, "tiempo_promedio": 15}
        - Logística: {"capacidad_carga": 1000, "velocidad_km_h": 60}
        """
    )
    
    # Capacidad y estado actual (UNIVERSAL para cualquier proceso)
    capacidad_maxima = models.FloatField(
        default=100.0,
        verbose_name="Capacidad Máxima",
        help_text="Capacidad máxima de este elemento (100 = 100% de capacidad)"
    )
    
    estado_actual = models.FloatField(
        default=100.0,
        verbose_name="Estado Actual (%)",
        help_text="Estado actual del elemento (% de capacidad operativa)"
    )
    
    # Unidad de medida (flexible según el contexto)
    unidad_medida = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        verbose_name="Unidad de Medida",
        help_text="Ej: unidades/hora, kg, clientes, documentos, litros, etc."
    )
    
    # Costo asociado (aplicable a cualquier industria)
    costo_operacion = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0.00,
        verbose_name="Costo de Operación",
        help_text="Costo asociado a este elemento (por período definido)"
    )
    
    # Criticidad en el proceso (universal)
    nivel_criticidad = models.CharField(
        max_length=10,
        choices=[
            ('baja', 'Baja'),
            ('media', 'Media'),
            ('alta', 'Alta'),
            ('critica', 'Crítica')
        ],
        default='media',
        verbose_name="Nivel de Criticidad",
        help_text="Qué tan crítico es este elemento para el proceso completo"
    )
    
    # Posición en el canvas (para React Flow)
    posicion_x = models.FloatField(
        default=0.0,
        verbose_name="Posición X"
    )
    
    posicion_y = models.FloatField(
        default=0.0,
        verbose_name="Posición Y"
    )
    
    # Estilo visual (opcional)
    color = models.CharField(
        max_length=7,
        default='#3B82F6',
        verbose_name="Color",
        help_text="Color en formato hexadecimal"
    )
    
    icono = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        verbose_name="Icono",
        help_text="Nombre del icono a usar en la visualización"
    )
    
    # Timestamps
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Nodo"
        verbose_name_plural = "Nodos"
        ordering = ['nombre']
    
    def __str__(self):
        return f"{self.nombre} ({self.get_tipo_nodo_display()})"
    
    def obtener_conexiones_entrada(self):
        """Retorna todas las conexiones que ENTRAN a este nodo"""
        return self.conexiones_entrantes.all()
    
    def obtener_conexiones_salida(self):
        """Retorna todas las conexiones que SALEN de este nodo"""
        return self.conexiones_salientes.all()
    
    def calcular_factor_limitante(self):
        """
        🎯 Calcula el factor limitante de este nodo
        LÓGICA UNIVERSAL aplicable a cualquier proceso:
        
        1. Si no tiene inputs, el límite es su propio estado actual
        2. Si tiene inputs, el límite es el input más bajo
        3. El resultado nunca puede exceder la capacidad propia
        
        Esta lógica funciona para:
        - Producción: limitado por materia prima más escasa
        - Servicios: limitado por recurso humano más ocupado
        - Logística: limitado por transporte más lento
        - etc.
        """
        entradas = self.obtener_conexiones_entrada()
        
        if not entradas.exists():
            # Sin dependencias: el límite es la capacidad propia
            return self.estado_actual
        
        # El factor limitante es el input más bajo (cuello de botella)
        estados_entrada = [conexion.calcular_flujo() for conexion in entradas]
        factor_minimo = min(estados_entrada) if estados_entrada else 100.0
        
        # No puede exceder la capacidad propia
        return min(factor_minimo, self.estado_actual)
    
    def es_cuello_botella(self):
        """
        Determina si este nodo es un cuello de botella
        (su estado actual es significativamente menor al de sus inputs)
        """
        factor = self.calcular_factor_limitante()
        return factor < 70.0  # Umbral configurable


# 🔗 MODELO: Conexion (Relación entre elementos del proceso)
class Conexion(models.Model):
    """
    Representa una conexión entre dos nodos.
    Define las dependencias entre elementos del proceso.
    GENÉRICA para cualquier tipo de relación en cualquier industria.
    """
    
    # Tipos de relaciones UNIVERSALES
    TIPOS_CONEXION = [
        ('requiere', 'Requiere'),                      # A requiere B para funcionar
        ('produce', 'Produce'),                        # A produce B como resultado
        ('depende_de', 'Depende de'),                  # A depende del estado de B
        ('alimenta', 'Alimenta'),                      # A alimenta el proceso B
        ('transforma', 'Transforma'),                  # A transforma B en algo
        ('valida', 'Valida'),                          # A valida/aprueba B
        ('informa', 'Informa/Comunica'),               # A informa estado a B
        ('condiciona', 'Condiciona'),                  # A condiciona la ejecución de B
        ('precede', 'Precede'),                        # A debe ocurrir antes que B
        ('complementa', 'Complementa'),                # A complementa a B
    ]
    
    # Relación con el grafo padre
    grafo = models.ForeignKey(
        Grafo,
        on_delete=models.CASCADE,
        related_name='conexiones',
        verbose_name="Grafo"
    )
    
    # Nodos origen y destino
    nodo_origen = models.ForeignKey(
        Nodo,
        on_delete=models.CASCADE,
        related_name='conexiones_salientes',
        verbose_name="Nodo Origen"
    )
    
    nodo_destino = models.ForeignKey(
        Nodo,
        on_delete=models.CASCADE,
        related_name='conexiones_entrantes',
        verbose_name="Nodo Destino"
    )
    
    # Tipo de relación
    tipo_conexion = models.CharField(
        max_length=20,
        choices=TIPOS_CONEXION,
        default='requiere',
        verbose_name="Tipo de Relación"
    )
    
    # Descripción de la relación
    descripcion = models.TextField(
        blank=True,
        null=True,
        verbose_name="Descripción de la Relación",
        help_text="Detalle de cómo se relacionan estos elementos"
    )
    
    # Peso de la conexión (importancia relativa)
    peso = models.FloatField(
        default=1.0,
        verbose_name="Peso/Importancia",
        help_text="Importancia relativa de esta conexión (1.0 = normal)"
    )
    
    # Factor de conversión/transformación
    factor_conversion = models.FloatField(
        default=1.0,
        verbose_name="Factor de Conversión",
        help_text="""
        Cuánto se transforma/convierte de origen a destino. Ejemplos:
        - Producción: 2 kg materia prima → 1 kg producto = 0.5
        - Servicios: 1 empleado → 10 clientes/hora = 10.0
        - Logística: 1 camión → 500 km = 500.0
        """
    )
    
    # Tiempo de transferencia/proceso (en minutos, flexible)
    tiempo_transferencia = models.FloatField(
        default=0.0,
        verbose_name="Tiempo de Transferencia",
        help_text="Tiempo que toma pasar de origen a destino (en minutos)"
    )
    
    # Condiciones para que la conexión esté activa
    condiciones_activacion = models.JSONField(
        default=dict,
        blank=True,
        verbose_name="Condiciones de Activación",
        help_text="Condiciones que deben cumplirse para que esta conexión esté activa"
    )
    
    # Metadata adicional (flexible según industria)
    metadata = models.JSONField(
        default=dict,
        blank=True,
        verbose_name="Metadata"
    )
    
    # Estado de la conexión
    esta_activa = models.BooleanField(
        default=True,
        verbose_name="Conexión Activa",
        help_text="Si esta relación está actualmente operativa"
    )
    
    # Timestamps
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Conexión"
        verbose_name_plural = "Conexiones"
        unique_together = ['grafo', 'nodo_origen', 'nodo_destino']
    
    def __str__(self):
        return f"{self.nodo_origen.nombre} → {self.nodo_destino.nombre}"
    
    def calcular_flujo(self):
        """
        Calcula cuánto "flujo" pasa por esta conexión.
        LÓGICA UNIVERSAL:
        
        Flujo = (Estado del Origen × Factor de Conversión × Peso) si está activa
        
        Aplicable a:
        - Producción: flujo de materiales
        - Servicios: flujo de clientes/solicitudes
        - Información: flujo de datos/documentos
        - Logística: flujo de mercancía
        """
        if not self.esta_activa:
            return 0.0
        
        flujo_base = self.nodo_origen.estado_actual * self.factor_conversion
        flujo_ponderado = flujo_base * self.peso
        
        return round(flujo_ponderado, 2)
    
    def validar_condiciones(self):
        """
        Valida si se cumplen las condiciones de activación
        Retorna True si la conexión debe estar activa
        """
        if not self.condiciones_activacion:
            return True
        
        # Aquí se pueden implementar validaciones complejas
        # basadas en el contenido de condiciones_activacion
        return self.esta_activa