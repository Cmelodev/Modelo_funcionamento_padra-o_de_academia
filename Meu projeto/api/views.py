from django.http import response
from django.shortcuts import render
from .serializers import *
from .models import *
from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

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
            try:
                instance = model.objects.get(**{id_field: pk})
            except model.DoesNotExist:
                return Response(
                    {"erro": f'Valor informado não existe'}, 
                    status= status.HTTP_404_NOT_FOUND)
            finally:
                serializer_instance = serializer(instance)
                return Response(serializer_instance.data, status=status.HTTP_200_OK)
        else:
            if queryset is None:
                try:
                    queryset =  model.objets.all()
                except Exception as e:
                    return Response(
                        {"erro": f'Erro ao buscar as entidades do banco'},
                        status= status.HTTP_400_BAD_REQUEST)
                finally:
                    serializer_instance = serializer(queryset, many=True)
                    return Response(serializer_instance.data, status=status.HTTP_200_OK)

    elif request.method == "POST":
        try:
            serializer_instance = serializer(data=request.data)
        except Exception as e:
            return Response(
                {"erro": f'Erro ao criar {nome_entidade}'},
                status= status.HTTP_400_BAD_REQUEST)
        if serializer_instance.isvalid():
            try:
                serializer.save()
            except Exception as e:
                return Response(
                    {f"{e}": f'{nome_entidade} não pode ser criado'}, 
                    status= status.HTTP_400_BAD_REQUEST)
            finally:
                return Response(
                    {"sucesso": f'{nome_entidade} criado com sucesso'},
                    status= status.HTTP_201_CREATED)
        else:
            return Response(serializer_instance.error, status = status.HTTP_404_NOT_FOUND)

    elif request.method == "PUT":
        if pk is not None:
            try:
                instance = model.objects.get(id_field = pk)
            except model.DoesNotExist:
                return Response(
                    {"erro": f'Valor informado não existe'}, 
                    status= status.HTTP_404_NOT_FOUND)
            finally:
                serializer_instance = serializer(instance, data=request.data)
        if serializer_instance.isvalid():
            try:
                serializer.save()
            except Exception as e:
                return Response(
                    {f"{e}": f'{nome_entidade} não pode ser atualizado'}, 
                    status= status.HTTP_400_BAD_REQUEST)
            finally:
                return Response(
                    {"sucesso": f'{nome_entidade} atualizado com sucesso'},
                    status= status.HTTP_200_OK)
        else:
            return Response(serializer_instance.error, status = status.HTTP_404_NOT_FOUND)

    elif request.method == "DELETE":
        if pk is not None:
            try:
                instance = model.objects.get(id_field = pk)
            except model.DoesNotExist:
                return Response(
                    {"erro": f'Valor informado não existe'}, 
                    status= status.HTTP_404_NOT_FOUND)
            try: 
                instance.delete()
            except Exception as e:
                return Response(
                    {f"{e}": f'{nome_entidade} não pode ser excluído'}, 
                    status= status.HTTP_400_BAD_REQUEST)
            finally:
                return Response(
                    {"sucesso": f'{nome_entidade} excluído com sucesso'}, 
                    status= status.HTTP_200_OK)
        else:
            return Response(
                {"erro": f'Valor informado não existe'}, 
                status= status.HTTP_404_NOT_FOUND)


#função para buscar os dados dos alunos
@api_view(['GET', 'POST', 'PUT', 'DELETE']) # decoretor para permitir os métodos GET, POST, PUT e DELETE
def Gestao_alunos(request, pk=None):               
    return crud_api(                                        
        request,
        model=Aluno,
        serializer=AlunoSerializer,
        id_field='id_Aluno',
        nome_entidade='Aluno',
        pk=pk
    )

@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def Gestao_planos(request, pk=None):
    return crud_api(
        request,
        model=Plano,
        serializer=PlanoSerializer,
        id_field='id_Plano',
        nome_entidade='Plano',
        pk=pk
    )

#função para buscar os dados dos planos
@api_view(['GET', 'POST', 'PUT', 'DELETE']) 
def Gestao_matriculas(request, pk=None):
    return crud_api(
        request,
        model=matricula,
        serializer=MatriculaSerializer,
        id_field='id_Matricula',
        nome_entidade='Matrícula',
        pk=pk
    )

#função para buscar os dados dos planos
@api_view(['GET', 'POST', 'PUT', 'DELETE']) 
def Gestao_pagamentos(request, pk=None):
    return crud_api(
        request,
        model=Pagamento,
        serializer=PagamentoSerializer,
        id_field='id_Pagamento',
        nome_entidade='Pagamento',
        pk=pk
    )


#função pra buscar os dados de treino
@api_view(['GET', 'POST', 'PUT', 'DELETE']) 
def Gestao_fichas_treino(request, pk=None):
    return crud_api(
        request,
        model=Ficha_Treino,
        serializer=Ficha_TreinoSerializer,
        id_field='id_Ficha',
        nome_entidade='Ficha de Treino',
        pk=pk
    )


#funcão para buscar os dados dos exercicio
@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def Gestao_exercicios(request, pk=None): 
    return crud_api(
        request,
        model=Exercicio,
        serializer=ExercicioSerializer,
        id_field='id_Exercicio',
        nome_entidade='Exercício',
        pk=pk
    )

