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
    
    path('funcionarios/cadastrar/', views.cadastro_funcionario, name='cadastro_funcionario'),
    # Adiciona a rota para a página de cadastro de funcionários.
    path('funcionarios/', views.lista_funcionarios, name='lista_funcionarios'),
    # Adiciona a rota para a página de listagem de funcionários.
    path('funcionarios/editar/<int:id>/', views.editar_funcionario, name='editar_funcionario'),
    # Adiciona a rota para a página de edição de funcionários, passando o ID do funcionário como parâmetro.
    path('funcionarios/excluir/<int:id>/', views.excluir_funcionario, name='excluir_funcionario'),
    # Adiciona a rota para a página de exclusão de funcionários, passando o ID do funcionário como parâmetro.
    
    path('equipamentos/cadastrar/', views.cadastro_equipamento, name='cadastro_equipamento'),
    # Adiciona a rota para a página de cadastro de equipamentos.
    path('equipamentos/', views.lista_equipamentos, name='lista_equipamentos'),
    path('equipamentos/editar/<int:id>/', views.editar_equipamento, name='editar_equipamento'),
    path('equipamentos/excluir/<int:id>/', views.excluir_equipamento, name='excluir_equipamento'),
]