from django.shortcuts import render, redirect, get_object_or_404
from django.db import transaction
from .models import Cliente, Funcionario, Equipamento, Celular, Computador, Servico, OrdemServico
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

# Funções para gerenciar computadores e celulares
def cadastro_computador(request):
    if request.method == 'POST':
        marca = request.POST.get('marca')
        modelo = request.POST.get('modelo')
        numero_serie = request.POST.get('numero_serie')
        defeito = request.POST.get('defeito')
        tipo = request.POST.get('tipo')
        processador = request.POST.get('processador')

        with transaction.atomic():
            equipamento = Equipamento.objects.create(
                marca=marca,
                modelo=modelo,
                numero_serie=numero_serie,
                defeito=defeito
            )

            Computador.objects.create(
                equipamento=equipamento,
                tipo=tipo,
                processador=processador
            )

        return redirect('lista_computadores')

    return render(request, 'assistencia/cadastro_computador.html')

def lista_computadores(request):
    computadores = Computador.objects.select_related('equipamento').all()

    return render(
        request,
        'assistencia/lista_computadores.html',
        {'computadores': computadores}
    )

def editar_computador(request, id):
    computador = get_object_or_404(
        Computador.objects.select_related('equipamento'),
        id=id
    )

    equipamento = computador.equipamento

    if request.method == 'POST':
        with transaction.atomic():
            equipamento.marca = request.POST.get('marca')
            equipamento.modelo = request.POST.get('modelo')
            equipamento.numero_serie = request.POST.get('numero_serie')
            equipamento.defeito = request.POST.get('defeito')
            equipamento.save()

            computador.tipo = request.POST.get('tipo')
            computador.processador = request.POST.get('processador')
            computador.save()

        return redirect('lista_computadores')

    return render(
        request,
        'assistencia/editar_computador.html',
        {'computador': computador}
    )

def excluir_computador(request, id):
    computador = get_object_or_404(
        Computador.objects.select_related('equipamento'),
        id=id
    )

    if request.method == 'POST':
        computador.equipamento.delete()
        return redirect('lista_computadores')

    return render(
        request,
        'assistencia/excluir_computador.html',
        {'computador': computador}
    )


def cadastro_celular(request):
    if request.method == 'POST':
        marca = request.POST.get('marca')
        modelo = request.POST.get('modelo')
        numero_serie = request.POST.get('numero_serie')
        defeito = request.POST.get('defeito')
        sistema_operacional = request.POST.get('sistema_operacional')

        with transaction.atomic():
            equipamento = Equipamento.objects.create(
                marca=marca,
                modelo=modelo,
                numero_serie=numero_serie,
                defeito=defeito
            )

            Celular.objects.create(
                equipamento=equipamento,
                sistema_operacional=sistema_operacional
            )

        return redirect('lista_celulares')

    return render(request, 'assistencia/cadastro_celular.html')


def lista_celulares(request):
    celulares = Celular.objects.select_related('equipamento').all()

    return render(
        request,
        'assistencia/lista_celulares.html',
        {'celulares': celulares}
    )


def editar_celular(request, id):
    celular = get_object_or_404(
        Celular.objects.select_related('equipamento'),
        id=id
    )

    equipamento = celular.equipamento

    if request.method == 'POST':
        with transaction.atomic():
            equipamento.marca = request.POST.get('marca')
            equipamento.modelo = request.POST.get('modelo')
            equipamento.numero_serie = request.POST.get('numero_serie')
            equipamento.defeito = request.POST.get('defeito')
            equipamento.save()

            celular.sistema_operacional = request.POST.get('sistema_operacional')
            celular.save()

        return redirect('lista_celulares')

    return render(
        request,
        'assistencia/editar_celular.html',
        {'celular': celular}
    )


def excluir_celular(request, id):
    celular = get_object_or_404(
        Celular.objects.select_related('equipamento'),
        id=id
    )

    if request.method == 'POST':
        celular.equipamento.delete()
        return redirect('lista_celulares')

    return render(
        request,
        'assistencia/excluir_celular.html',
        {'celular': celular}
    )

# Funções para gerenciar serviços

def cadastro_servico(request):
    if request.method == 'POST':
        descricao = request.POST.get('descricao')
        valor = request.POST.get('valor')

        Servico.objects.create(
            descricao=descricao,
            valor=valor
        )

        return redirect('lista_servicos')

    return render(request, 'assistencia/cadastro_servico.html')


def lista_servicos(request):
    servicos = Servico.objects.all()

    return render(
        request,
        'assistencia/lista_servicos.html',
        {'servicos': servicos}
    )


def editar_servico(request, id):
    servico = get_object_or_404(Servico, id=id)

    if request.method == 'POST':
        servico.descricao = request.POST.get('descricao')
        servico.valor = request.POST.get('valor')
        servico.save()

        return redirect('lista_servicos')

    return render(
        request,
        'assistencia/editar_servico.html',
        {'servico': servico}
    )


def excluir_servico(request, id):
    servico = get_object_or_404(Servico, id=id)

    if request.method == 'POST':
        servico.delete()
        return redirect('lista_servicos')

    return render(
        request,
        'assistencia/excluir_servico.html',
        {'servico': servico}
    )

# Funções para gerenciar ordens de serviço

def cadastro_ordem_servico(request):
    if request.method == 'POST':
        cliente = get_object_or_404(
            Cliente,
            id=request.POST.get('cliente')
        )

        funcionario = get_object_or_404(
            Funcionario,
            id=request.POST.get('funcionario')
        )

        equipamento = get_object_or_404(
            Equipamento,
            id=request.POST.get('equipamento')
        )

        servico = get_object_or_404(
            Servico,
            id=request.POST.get('servico')
        )

        status = request.POST.get('status')

        OrdemServico.objects.create(
            cliente=cliente,
            funcionario=funcionario,
            equipamento=equipamento,
            servico=servico,
            status=status,
            valor=servico.valor
        )

        return redirect('lista_ordens_servico')

    return render(
        request,
        'assistencia/cadastro_ordem_servico.html',
        {
            'clientes': Cliente.objects.all(),
            'funcionarios': Funcionario.objects.all(),
            'equipamentos': Equipamento.objects.all(),
            'servicos': Servico.objects.all(),
            'status_choices': OrdemServico.STATUS_CHOICES
        }
    )
def lista_ordens_servico(request):
    ordens = OrdemServico.objects.select_related(
        'cliente',
        'funcionario',
        'equipamento',
        'servico'
    ).all()

    return render(
        request,
        'assistencia/lista_ordens_servico.html',
        {'ordens': ordens}
    )

def editar_ordem_servico(request, numero):
    ordem = get_object_or_404(
        OrdemServico.objects.select_related(
            'cliente',
            'funcionario',
            'equipamento',
            'servico'
        ),
        numero=numero
    )

    if request.method == 'POST':
        ordem.cliente = get_object_or_404(
            Cliente,
            id=request.POST.get('cliente')
        )

        ordem.funcionario = get_object_or_404(
            Funcionario,
            id=request.POST.get('funcionario')
        )

        ordem.equipamento = get_object_or_404(
            Equipamento,
            id=request.POST.get('equipamento')
        )

        ordem.servico = get_object_or_404(
            Servico,
            id=request.POST.get('servico')
        )

        ordem.status = request.POST.get('status')
        ordem.valor = ordem.servico.valor

        ordem.save()

        return redirect('lista_ordens_servico')

    return render(
        request,
        'assistencia/editar_ordem_servico.html',
        {
            'ordem': ordem,
            'clientes': Cliente.objects.all(),
            'funcionarios': Funcionario.objects.all(),
            'equipamentos': Equipamento.objects.all(),
            'servicos': Servico.objects.all(),
            'status_choices': OrdemServico.STATUS_CHOICES
        }
    )
def excluir_ordem_servico(request, numero):
    ordem = get_object_or_404(
        OrdemServico.objects.select_related(
            'cliente',
            'funcionario',
            'equipamento',
            'servico'
        ),
        numero=numero
    )

    if request.method == 'POST':
        ordem.delete()
        return redirect('lista_ordens_servico')

    return render(
        request,
        'assistencia/excluir_ordem_servico.html',
        {'ordem': ordem}
    )
