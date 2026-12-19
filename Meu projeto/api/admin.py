from django.contrib import admin

from .models import Aluno, Plano, Professor, matricula, Ficha_Treino, Exercicio, Pagamento

# Register your models here.
admin.site.register(Aluno)
admin.site.register(Plano)
admin.site.register(Professor)
admin.site.register(matricula)
admin.site.register(Ficha_Treino)
admin.site.register(Exercicio)
admin.site.register(Pagamento)

