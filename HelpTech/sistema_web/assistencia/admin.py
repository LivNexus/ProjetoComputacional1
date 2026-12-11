from django.contrib import admin

# Register your models here.
from .models import Cliente, Funcionario, Equipamento, Celular, Computador, Servico, OrdemServico

admin.site.site_header = "HelpTech - Administração"
admin.site.register(Cliente)
admin.site.register(Funcionario)
admin.site.register(Equipamento)
admin.site.register(Celular)
admin.site.register(Computador)
admin.site.register(Servico)
admin.site.register(OrdemServico)