from django.db import models

# Create your models here.
class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    cpf = models.CharField(max_length=14, unique=True)
    telefone = models.CharField(max_length=20)
    endereco = models.CharField(max_length=200)

    def __str__(self):
        return self.nome 

class Funcionario(models.Model):
    nome = models.CharField(max_length=100)
    cpf = models.CharField(max_length=14, unique=True)
    telefone = models.CharField(max_length=20)
    matricula = models.PositiveIntegerField(unique=True)
    especialidade = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

# parte dos equipamentos
class Equipamento(models.Model):
    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    numero_serie = models.CharField(max_length=100, unique=True)
    defeito = models.TextField()

    def __str__(self):
        return f"{self.marca} {self.modelo}"


class Celular(models.Model):
    equipamento = models.OneToOneField(
        Equipamento,
        on_delete=models.CASCADE,
        related_name='celular'
    )
    sistema_operacional = models.CharField(max_length=100)

    def __str__(self):
        return f"Celular: {self.equipamento}"


class Computador(models.Model):
    equipamento = models.OneToOneField(
        Equipamento,
        on_delete=models.CASCADE,
        related_name='computador'
    )
    tipo = models.CharField(max_length=100)
    processador = models.CharField(max_length=100)

    def __str__(self):
        return f"Computador: {self.equipamento}"

    
# parte dos serviços
class Servico(models.Model):
    descricao = models.CharField(max_length=200)
    valor = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.descricao  


# parte da ordem de serviço
class OrdemServico(models.Model):

    STATUS_CHOICES = [
        ('ABERTA', 'Aberta'),
        ('EM_ANDAMENTO', 'Em andamento'),
        ('FINALIZADA', 'Finalizada'),
    ]

    numero = models.AutoField(primary_key=True)

    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.PROTECT,
        related_name='ordens_servico'
    )

    funcionario = models.ForeignKey(
        Funcionario,
        on_delete=models.PROTECT,
        related_name='ordens_servico'
    )

    equipamento = models.ForeignKey(
        Equipamento,
        on_delete=models.PROTECT,
        related_name='ordens_servico'
    )

    servico = models.ForeignKey(
        Servico,
        on_delete=models.PROTECT,
        related_name='ordens_servico'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='ABERTA'
    )

    valor = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"OS #{self.numero} - {self.cliente.nome}"

    def calcular_total(self):
        return self.valor