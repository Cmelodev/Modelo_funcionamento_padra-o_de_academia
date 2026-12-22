from django.shortcuts import render
from .serializers import *
from .models import *
from rest_framework import viewsets, api_view, response, status

def crud_api(
        request,
        *,
        model,
        serializer,
        id_field,
        nome_entidade,
        pk=None,
        queryset=None
):
    if request.method == "GET":
        if pk is not None:
            instance = model.objects.get(**{id_field: pk})
            if instance is None:
                return response.Response(
                    {"erro": f'Valor informado não existe'}, 
                    status= status.HTTP_404_NOT_FOUND)
            serializer_instance = serializer(instance)
            return response.Response(serializer_instance.data, status=status.HTTP_200_OK)
        else:
            if queryset is  None:
                queryset =  model.objets.all()
            serializer_instance = serializer(queryset, many=True)
            return response.Response(serializer_instance.data, status=status.HTTP_200_OK)

    elif request.method == "POST":
        serializer_instance = serializer(data=request.data)
        if serializer_instance.isvalid():
            try:
                serializer.save()
            except Exception as e:
                return response.Response(
                    {f"{e}": f'{nome_entidade} não pode ser criado'}, 
                    status= status.HTTP_400_BAD_REQUEST)
            finally:
                return response.Response(
                    {"sucesso": f'{nome_entidade} criado com sucesso'},
                    status= status.HTTP_201_CREATED)
        else:
            return response.Response(serializer_instance.error, status = status.HTTP_404_NOT_FOUND)

    elif request.method == "PUT":
        if pk is None:
            return response.Response(
                {"erro": f'Valor informado não existe'}, 
                status= status.HTTP_404_NOT_FOUND)
        instance = model.objects.get(id_field = pk)
        if instance is None:
            return response.Response(
                {"erro": f'Valor informado não existe'}, 
                status= status.HTTP_404_NOT_FOUND)
        serializer_instance = serializer(instance, data=request.data)
        if serializer_instance.isvalid():
            try:
                serializer.save()
            except Exception as e:
                return response.Response(
                    {f"{e}": f'{nome_entidade} não pode ser atualizado'}, 
                    status= status.HTTP_400_BAD_REQUEST)
            finally:
                return response.Response(
                    {"sucesso": f'{nome_entidade} atualizado com sucesso'},
                    status= status.HTTP_200_OK)
        else:
            return response.Response(serializer_instance.error, status = status.HTTP_404_NOT_FOUND)

    elif request.method == "DELETE":
        if pk is not None:
            instance = model.objects.get(id_field = pk)
            if instance is None:
                return response.Response(
                    {"erro": f'Valor informado não existe'}, 
                    status= status.HTTP_404_NOT_FOUND)
            try: 
                instance.delete()
            except Exception as e:
                return response.Response(
                    {f"{e}": f'{nome_entidade} não pode ser excluído'}, 
                    status= status.HTTP_400_BAD_REQUEST)
            finally:
                return response.Response(
                    {"sucesso": f'{nome_entidade} excluído com sucesso'}, 
                    status= status.HTTP_200_OK)
        else:
            return response.Response(
                {"erro": f'Valor informado não existe'}, 
                status= status.HTTP_404_NOT_FOUND)



@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def Gestão_alunos(request, pk=None):
    return crud_api(
        request,
        model=Aluno,
        serializer=AlunoSerializer,
        id_field='id_Aluno',
        nome_entidade='Aluno',
        pk=pk
    )

@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def Gestão_planos(request, pk=None):
    return crud_api(
        request,
        model=Plano,
        serializer=PlanoSerializer,
        id_field='id_Plano',
        nome_entidade='Plano',
        pk=pk
    )

@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def Gestão_matriculas(request, pk=None):
    return crud_api(
        request,
        model=matricula,
        serializer=MatriculaSerializer,
        id_field='id_Matricula',
        nome_entidade='Matrícula',
        pk=pk
    )

@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def Gestão_pagamentos(request, pk=None):
    return crud_api(
        request,
        model=Pagamento,
        serializer=PagamentoSerializer,
        id_field='id_Pagamento',
        nome_entidade='Pagamento',
        pk=pk
    )

@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def Gestão_fichas_treino(request, pk=None):
    return crud_api(
        request,
        model=Ficha_Treino,
        serializer=Ficha_TreinoSerializer,
        id_field='id_Ficha',
        nome_entidade='Ficha de Treino',
        pk=pk
    )

@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def Gestão_exercicios(request, pk=None):
    return crud_api(
        request,
        model=Exercicio,
        serializer=ExercicioSerializer,
        id_field='id_Exercicio',
        nome_entidade='Exercício',
        pk=pk
    )

# Create your views here.
