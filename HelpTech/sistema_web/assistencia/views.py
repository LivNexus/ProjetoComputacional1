from django.shortcuts import render, redirect, get_object_or_404
from .models import (Cliente, Funcionario, Equipamento, Celular, Computador, Servico, OrdemServico)
# Create your views here.

# Função para renderizar a página inicial da aplicação.
def inicio(request):
    return render(request, 'assistencia/inicio.html')

# Função para cadastrar um novo cliente. Ela verifica se o método da requisição é POST, pega os dados do formulário e cria um novo registro no banco de dados.
def cadastro_cliente(request):
    if request.method == 'POST': # verifica se o formulário foi enviado.
        nome = request.POST.get('nome')
        cpf = request.POST.get('cpf')            #Pega o conteúdo digitado em cada campo.
        telefone = request.POST.get('telefone')
        endereco = request.POST.get('endereco')

        Cliente.objects.create( #Cria e salva um cliente no banco de dados
            nome=nome,
            cpf=cpf,
            telefone=telefone,
            endereco=endereco
        ) 

        return redirect('cadastro_cliente') # Retorna à página de cadastro depois de salvar.

    return render(request, 'assistencia/cadastro_cliente.html')

# Busca todos os clientes salvos no banco de dados e envia os registros para o HTML.
def lista_clientes(request):
    clientes = Cliente.objects.all()

    return render(
        request,
        'assistencia/lista_clientes.html',
        {'clientes': clientes}
    )

# Função para editar um cliente, Ela busca o cliente pelo ID e atualiza os campos com os novos valores enviados pelo formulário.
def editar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)

    if request.method == 'POST':
        cliente.nome = request.POST.get('nome')
        cliente.cpf = request.POST.get('cpf')
        cliente.telefone = request.POST.get('telefone')
        cliente.endereco = request.POST.get('endereco')

        cliente.save()

        return redirect('lista_clientes')

    return render(
        request,
        'assistencia/editar_cliente.html',
        {'cliente': cliente}
    )

# Função para excluir um cliente, Ela apresenta uma confirmação antes de excluir. 
# O cliente só será removido quando o usuário clicar no botão de confirmação.
def excluir_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)

    if request.method == 'POST':
        cliente.delete()
        return redirect('lista_clientes')

    return render(
        request,
        'assistencia/excluir_cliente.html',
        {'cliente': cliente}
    )


def cadastro_funcionario(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        cpf = request.POST.get('cpf')
        telefone = request.POST.get('telefone')
        matricula = request.POST.get('matricula')
        especialidade = request.POST.get('especialidade')

        Funcionario.objects.create(
            nome=nome,
            cpf=cpf,
            telefone=telefone,
            matricula=matricula,
            especialidade=especialidade
        )

        return redirect('cadastro_funcionario')

    return render(request, 'assistencia/cadastro_funcionario.html')

def lista_funcionarios(request):
    funcionarios = Funcionario.objects.all()

    return render(
        request,
        'assistencia/lista_funcionarios.html',
        {'funcionarios': funcionarios}
    )

def editar_funcionario(request, id):
    funcionario = get_object_or_404(Funcionario, id=id)

    if request.method == 'POST':
        funcionario.nome = request.POST.get('nome')
        funcionario.cpf = request.POST.get('cpf')
        funcionario.telefone = request.POST.get('telefone')
        funcionario.matricula = request.POST.get('matricula')
        funcionario.especialidade = request.POST.get('especialidade')

        funcionario.save()

        return redirect('lista_funcionarios')

    return render(
        request,
        'assistencia/editar_funcionario.html',
        {'funcionario': funcionario}
    )

def excluir_funcionario(request, id):
    funcionario = get_object_or_404(Funcionario, id=id)

    if request.method == 'POST':
        funcionario.delete()
        return redirect('lista_funcionarios')

    return render(
        request,
        'assistencia/excluir_funcionario.html',
        {'funcionario': funcionario}
    )

def cadastro_equipamento(request):
    if request.method == 'POST':
        marca = request.POST.get('marca')
        modelo = request.POST.get('modelo')
        numero_serie = request.POST.get('numero_serie')
        defeito = request.POST.get('defeito')

        Equipamento.objects.create(
            marca=marca,
            modelo=modelo,
            numero_serie=numero_serie,
            defeito=defeito
        )

        return redirect('cadastro_equipamento')

    return render(request, 'assistencia/cadastro_equipamento.html')

def lista_equipamentos(request):
    equipamentos = Equipamento.objects.all()

    return render(
        request,
        'assistencia/lista_equipamentos.html',
        {'equipamentos': equipamentos}
    )

def editar_equipamento(request, id):
    equipamento = get_object_or_404(Equipamento, id=id)

    if request.method == 'POST':
        equipamento.marca = request.POST.get('marca')
        equipamento.modelo = request.POST.get('modelo')
        equipamento.numero_serie = request.POST.get('numero_serie')
        equipamento.defeito = request.POST.get('defeito')

        equipamento.save()

        return redirect('lista_equipamentos')

    return render(
        request,
        'assistencia/editar_equipamento.html',
        {'equipamento': equipamento}
    )

def excluir_equipamento(request, id):
    equipamento = get_object_or_404(Equipamento, id=id)

    if request.method == 'POST':
        equipamento.delete()
        return redirect('lista_equipamentos')

    return render(
        request,
        'assistencia/excluir_equipamento.html',
        {'equipamento': equipamento}
    )
