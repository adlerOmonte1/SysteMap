from django.apps import AppConfig

class GraphsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.graphs'  # ⚠️ IMPORTANTE: nombre completo con apps.
    verbose_name = 'Grafos y Blueprints'  # Nombre legible