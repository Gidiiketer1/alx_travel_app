from django.apps import AppConfig

class ListingsConfig(AppConfig):  # rename this
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'listings'  # this must exactly match your app folder name
