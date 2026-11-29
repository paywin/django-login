from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect, render

from accounts.forms import LoginClinAiForm
from accounts.models import PerfilClinAi


class AcessoView(LoginView):
    authentication_form = LoginClinAiForm
    template_name = "accounts/login.html"
    redirect_authenticated_user = True


@login_required
def inicio(request):
    perfil, _ = PerfilClinAi.objects.get_or_create(usuario=request.user)
    return render(request, "accounts/home.html", {"perfil": perfil})


@login_required
def sair(request):
    if request.method == "POST":
        logout(request)
        return redirect("accounts:login")
    return redirect("accounts:home")
