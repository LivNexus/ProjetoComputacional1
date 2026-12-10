from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('clientes/cadastrar/', views.cadastro_cliente, name='cadastro_cliente'),
    path('clientes/', views.lista_clientes, name='lista_clientes'),
]