from django.apps import AppConfig

class NotaryAppConfig(AppConfig):
    name = 'NotaryApp'

    def ready(self):
        import NotaryApp.signals  # This will import and register the signal
