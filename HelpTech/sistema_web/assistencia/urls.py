from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    # Adiciona a rota para a página inicial da aplicação.
    path('clientes/cadastrar/', views.cadastro_cliente, name='cadastro_cliente'), 
    # Adiciona a rota para a página de cadastro de clientes.
    path('clientes/', views.lista_clientes, name='lista_clientes'),
    # Adiciona a rota para a página de listagem de clientes.
    path('clientes/editar/<int:id>/', views.editar_cliente, name='editar_cliente'),
    # Adiciona a rota para a página de edição de clientes, passando o ID do cliente como parâmetro.
    path('clientes/excluir/<int:id>/', views.excluir_cliente, name='excluir_cliente'),
    # Adiciona a rota para a página de exclusão de clientes, passando o ID do cliente como parâmetro.
]