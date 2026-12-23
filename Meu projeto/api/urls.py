from django.urls import path, include
from .views import (
    Gestao_alunos,
    Gestao_exercicios,
    Gestao_matriculas,
    Gestao_planos,
    Gestao_pagamentos,
    Gestao_fichas_treino
)


urlpatterns = [
    path('alunos/<int:pk>/', Gestao_alunos, name='Gestao_alunos'),
    path('alunos/', Gestao_alunos, name='Gestao_alunos'),
    path('planos/<int:pk>/', Gestao_planos, name='Gestao_planos'),
    path('planos/', Gestao_planos, name='Gestao_planos'),
    path('matriculas/<int:pk>/', Gestao_matriculas, name='Gestao_matriculas'),
    path('matriculas/', Gestao_matriculas, name='Gestao_matriculas'),
    path('pagamentos/<int:pk>/', Gestao_pagamentos, name='Gestao_pagamentos'),
    path('pagamentos/', Gestao_pagamentos, name='Gestao_pagamentos'),
    path('fichas-treino/<int:pk>/', Gestao_fichas_treino, name='Gestao_fichas_treino'),
    path('fichas-treino/', Gestao_fichas_treino, name='Gestao_fichas_treino'),
    path('exercicios/<int:pk>/', Gestao_exercicios, name='Gestao_exercicios'),
]