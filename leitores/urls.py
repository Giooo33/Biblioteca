#A urls configura as rotas do aplicativo 'leitores'

from django.urls import path
from . import views

urlpatterns = [
    path('', views.leitores, name='leitores'), # Rota para a página principal dos leitores
]