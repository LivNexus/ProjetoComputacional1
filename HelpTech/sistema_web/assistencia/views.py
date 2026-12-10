from django.shortcuts import render

# Create your views here.
def inicio(request):
    return render(request, 'assistencia/inicio.html')


from django.shortcuts import render, redirect
from .models import Cliente

def inicio(request):
    return render(request, 'assistencia/inicio.html')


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