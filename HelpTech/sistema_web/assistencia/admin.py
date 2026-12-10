from django.contrib import admin

# Register your models here.
from .models import Cliente, Funcionario

admin.site.register(Cliente)
admin.site.register(Funcionario)