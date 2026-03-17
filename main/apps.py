from django.apps import AppConfig
from django.conf import settings


class MainConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'main'

    def ready(self):
        from django.contrib.auth.models import Group
        from django.db.models.signals import post_save
        
        # quando um usuário é criado, adiciona ele ao grupo "default"
        def add_to_default_group(sender, **kwargs):
            user = kwargs.get('instance')
            if kwargs.get('created') and not user.is_staff:
                default_group, created = Group.objects.get_or_create(name='default')
                default_group.user_set.add(user)

        post_save.connect(add_to_default_group, sender=settings.AUTH_USER_MODEL)