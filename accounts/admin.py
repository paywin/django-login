from django.contrib import admin

from accounts.models import PerfilClinAi


@admin.register(PerfilClinAi)
class PerfilClinAiAdmin(admin.ModelAdmin):
    list_display = ("usuario", "tipo", "criado_em")
    list_filter = ("tipo",)
    search_fields = ("usuario__email", "usuario__first_name", "usuario__last_name")
    autocomplete_fields = ("usuario",)
