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
    path('computadores/cadastrar/', views.cadastro_computador, name='cadastro_computador'),
    # Adiciona a rota para a página de cadastro de computadores.
    path('computadores/', views.lista_computadores, name='lista_computadores'),
    # Adiciona a rota para a página de listagem de computadores.
    path('computadores/editar/<int:id>/', views.editar_computador, name='editar_computador'),
    path('computadores/excluir/<int:id>/', views.excluir_computador, name='excluir_computador'),
    # Adiciona a rota para a página de edição de computadores, passando o ID do computador como parâmetro.
    path('computadores/editar/<int:id>/', views.editar_computador, name='editar_computador'),
    path('computadores/excluir/<int:id>/', views.excluir_computador, name='excluir_computador'),
    # Adiciona a rota para a página de exclusão de computadores, passando o ID do computador como parâmetro.
    path('celulares/cadastrar/', views.cadastro_celular, name='cadastro_celular'),
    path('celulares/', views.lista_celulares, name='lista_celulares'),
    path('celulares/editar/<int:id>/', views.editar_celular, name='editar_celular'),
    path('celulares/excluir/<int:id>/', views.excluir_celular, name='excluir_celular'),
    # Adiciona a rota para a página de cadastro de serviços.
    path('servicos/cadastrar/', views.cadastro_servico, name='cadastro_servico'),
    path('servicos/', views.lista_servicos, name='lista_servicos'),
    path('servicos/editar/<int:id>/', views.editar_servico, name='editar_servico'),
    path('servicos/excluir/<int:id>/', views.excluir_servico, name='excluir_servico'),
    # Adiciona a rota para a página de cadastro de ordens de serviço.
    path('ordens-servico/cadastrar/', views.cadastro_ordem_servico, name='cadastro_ordem_servico'),
    path('ordens-servico/', views.lista_ordens_servico, name='lista_ordens_servico'),
    path('ordens-servico/editar/<int:numero>/', views.editar_ordem_servico, name='editar_ordem_servico'),
    path('ordens-servico/excluir/<int:numero>/', views.excluir_ordem_servico, name='excluir_ordem_servico'),
]