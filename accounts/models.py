from django.conf import settings
from django.db import models


class PerfilClinAi(models.Model):
    class Tipo(models.TextChoices):
        PACIENTE = "paciente", "Paciente"
        MEDICO = "medico", "Médico"

    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="perfil_clinai",
        verbose_name="usuário",
    )
    tipo = models.CharField(
        "tipo de acesso",
        max_length=12,
        choices=Tipo.choices,
        default=Tipo.PACIENTE,
    )
    criado_em = models.DateTimeField("criado em", auto_now_add=True)

    class Meta:
        verbose_name = "perfil ClinAi"
        verbose_name_plural = "perfis ClinAi"
        ordering = ["usuario__email"]

    def __str__(self):
        return f"{self.usuario.email} — {self.get_tipo_display()}"
