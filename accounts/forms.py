from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.core.exceptions import ValidationError

from accounts.models import PerfilClinAi


class LoginClinAiForm(AuthenticationForm):
    username = forms.EmailField(
        label="E-mail",
        widget=forms.EmailInput(
            attrs={
                "autofocus": True,
                "autocomplete": "username",
                "placeholder": "voce@exemplo.com",
                "class": "input-control",
            }
        ),
    )
    tipo = forms.ChoiceField(
        label="Quero acessar como",
        choices=PerfilClinAi.Tipo.choices,
        widget=forms.Select(attrs={"class": "input-control"}),
    )
    password = forms.CharField(
        label="Senha",
        strip=False,
        widget=forms.PasswordInput(
            attrs={
                "autocomplete": "current-password",
                "placeholder": "Digite sua senha",
                "class": "input-control",
            }
        ),
    )

    error_messages = {
        **AuthenticationForm.error_messages,
        "invalid_login": "E-mail, senha ou tipo de acesso incorretos. Confira os dados e tente novamente.",
    }

    def clean(self):
        cleaned_data = super().clean()
        user = self.get_user()
        tipo_selecionado = cleaned_data.get("tipo")
        if user and tipo_selecionado:
            perfil, _ = PerfilClinAi.objects.get_or_create(usuario=user)
            if perfil.tipo != tipo_selecionado:
                raise ValidationError(self.error_messages["invalid_login"], code="invalid_login")
        return cleaned_data
