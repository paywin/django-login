from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend


class EmailBackend(ModelBackend):
    """Autentica usuários pelo e-mail usando o armazenamento de usuários do Django."""

    def authenticate(self, request, username=None, password=None, **kwargs):
        email = username or kwargs.get("email")
        if not email or password is None:
            return None

        User = get_user_model()
        try:
            user = User._default_manager.get(email__iexact=email.strip())
        except User.DoesNotExist:
            # Faz a verificação de hash também para e-mails inexistentes.
            User().set_password(password)
            return None
        except User.MultipleObjectsReturned:
            # O User padrão não exige unicidade no e-mail; nesse caso o acesso
            # é recusado até que o cadastro seja corrigido no admin.
            return None

        if user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None
