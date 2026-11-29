from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver

from accounts.models import PerfilClinAi


@receiver(post_save, sender=get_user_model())
def criar_perfil_clinai(sender, instance, created, **kwargs):
    if created:
        PerfilClinAi.objects.get_or_create(usuario=instance)
