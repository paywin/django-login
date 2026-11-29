from django.urls import path

from accounts.views import AcessoView, inicio, sair

app_name = "accounts"

urlpatterns = [
    path("entrar/", AcessoView.as_view(), name="login"),
    path("inicio/", inicio, name="home"),
    path("sair/", sair, name="logout"),
]
