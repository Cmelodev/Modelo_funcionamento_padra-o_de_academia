from django.urls import path, include
from .views import(
    Gestão_alunos,
    Gestão_planos,
    Gestão_matriculas,
    Gestão_pagamentos,
    Gestão_fichas_treino,
    Gestão_exercicios
)

urlspatterns = [
    path('alunos/<int:pk>/', Gestão_alunos, name='Gestão_alunos'),
    path('planos/<int:pk>/', Gestão_planos, name='Gestão_planos'),
    path('matriculas/<int:pk>/', Gestão_matriculas, name='Gestão_matriculas'),
    path('pagamentos/<int:pk>/', Gestão_pagamentos, name='Gestão_pagamentos'),
    path('fichas-treino/<int:pk>/', Gestão_fichas_treino, name='Gestão_fichas_treino'),
    path('exercicios/<int:pk>/', Gestão_exercicios, name='Gestão_exercicios'),
]