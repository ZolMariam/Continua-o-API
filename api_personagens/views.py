from django.shortcuts import render
from rest_framework.decorators import api_view
from .models import Obra, AtorDublador, Personagem, Habilidade, Relacionamento, Personagem_Habilidade
from .serializers import ObraSerializer, AtorDubladorSerializer, PersonagemSerializer, HabilidadeSerializer, RelacionamentoSerializer, Personagem_Habilidade_Serializer
from rest_framework.response import Response
from rest_framework import status


#obra
@api_view(['GET', 'DELETE'])
def obra_pegar_deletar(request,id):
    try:
        obra = Obra.objects.get(pk=id)
    except Obra.DoesNotExist:
        return Response({"Mensagem": "Obra não encontrada"}, status=status.HTTP_404_NOT_FOUND)
   
    if request.method == "GET":
        serializer = ObraSerializer(obra)
        return Response(serializer.data)
    if request.method == "DELETE":
        obra.delete()
        return Response({"Mensagem": "Obra Deletado com Sucesso"})

@api_view(['PUT', 'PATCH'])
def atualizar_obra(request, id):
    try:
        obra = Obra.objects.get(pk=id)
    except Obra.DoesNotExist:
        return Response({'Mensagem': 'Obra nao encontrada'}, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'PUT':
        serializer = ObraSerializer(obra, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"Mensagem": 'Obra atualizada com sucesso'})
        return Response({'Mensagem': 'Formato invalido'}, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'PATCH':
        serializer = ObraSerializer(obra, data=request.data, partial=True) #partial porque hace modificaciones parciales
        if serializer.is_valid():
            serializer.save()
            return Response({"Mensagem": 'Obra atualizada com sucesso'})
        return Response({'Mensagem': 'Formato invalido'}, status=status.HTTP_400_BAD_REQUEST)
    
#ator dublador
@api_view(['GET', 'DELETE'])
def ator_dublador_pegar_deletar(request, id):
    try:
        ator_dublador = AtorDublador.objects.get(pk=id)
    except AtorDublador.DoesNotExist:
        return Response({'Mensagem': 'Ator nao encontrado'}, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        serializer = AtorDubladorSerializer(ator_dublador)
        return Response(serializer.data)
    elif request.method == 'DELETE':
        ator_dublador.delete()
        return Response({'Mensagem': 'Ator dublador deletado com sucesso'})
    
@api_view(['PUT', 'PATCH'])
def atualizar_ator_dublador(request, id):
    try:
        ator_dublador = AtorDublador.objects.get(pk=id)
    except AtorDublador.DoesNotExist:
        return Response({"Mensagem": "Ator nao enontrado"}, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'PUT':
        serializer = AtorDubladorSerializer(ator_dublador, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"Mensagem": "Formato invalido"}, status= status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'PATCH':
        serializer = AtorDubladorSerializer(ator_dublador, data = request.data, partial = True)
        if serializer.is_valid():
            serializer.save()
            return Response({"Mensagem": 'Ator atualizado com sucesso'})
        return Response({"Mensagem": "Formato invalido"}, status=status.HTTP_400_BAD_REQUEST)
    
#personagem 
@api_view(['GET', 'DELETE'])
def personagem_pegar_deletar(request, id):
    try:
        personagem = Personagem.objects.get(pk=id)
    except Personagem.DoesNotExist:
        return Response({'Mensagem': 'Personagem não encontrado'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = PersonagemSerializer(personagem)
        return Response(serializer.data)

    elif request.method == 'DELETE':
        personagem.delete()
        return Response({'Mensagem': 'Personagem deletado com sucesso'})

@api_view(['PUT', 'PATCH'])
def atualizar_personagem(request, id):
    try:
        personagem = Personagem.objects.get(pk=id)
    except Personagem.DoesNotExist:
        return Response({'Mensagem': 'Personagem não encontrado'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'PUT':
        serializer = PersonagemSerializer(personagem, data=request.data)
    else:
        serializer = PersonagemSerializer(personagem, data=request.data, partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response({"Mensagem": "Personagem atualizado com sucesso"})

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#habilidade
@api_view(['GET', 'DELETE'])
def habilidade_pegar_deletar(request, id):
    try:
        habilidade = Habilidade.objects.get(pk=id)
    except Habilidade.DoesNotExist:
        return Response({'Mensagem': 'Habilidade não encontrada'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = HabilidadeSerializer(habilidade)
        return Response(serializer.data)

    elif request.method == 'DELETE':
        habilidade.delete()
        return Response({'Mensagem': 'Habilidade deletada com sucesso'})

@api_view(['PUT', 'PATCH'])
def atualizar_habilidade(request, id):
    try:
        habilidade = Habilidade.objects.get(pk=id)
    except Habilidade.DoesNotExist:
        return Response({'Mensagem': 'Habilidade não encontrada'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'PUT':
        serializer = HabilidadeSerializer(habilidade, data=request.data)
    else:
        serializer = HabilidadeSerializer(habilidade, data=request.data, partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response({"Mensagem": "Habilidade atualizada com sucesso"})

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#relacionamento
@api_view(['GET', 'DELETE'])
def relacionamento_pegar_deletar(request, id):
    try:
        rel = Relacionamento.objects.get(pk=id)
    except Relacionamento.DoesNotExist:
        return Response({'Mensagem': 'Relacionamento não encontrado'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = RelacionamentoSerializer(rel)
        return Response(serializer.data)

    elif request.method == 'DELETE':
        rel.delete()
        return Response({'Mensagem': 'Relacionamento deletado com sucesso'})

@api_view(['PUT', 'PATCH'])
def atualizar_relacionamento(request, id):
    try:
        rel = Relacionamento.objects.get(pk=id)
    except Relacionamento.DoesNotExist:
        return Response({'Mensagem': 'Relacionamento não encontrado'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'PUT':
        serializer = RelacionamentoSerializer(rel, data=request.data)
    else:
        serializer = RelacionamentoSerializer(rel, data=request.data, partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response({"Mensagem": "Relacionamento atualizado com sucesso"})

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#Personagem habilidade
@api_view(['GET', 'DELETE'])
def personagem_habilidade_pegar_deletar(request, id):
    try:
        ph = Personagem_Habilidade.objects.get(pk=id)
    except Personagem_Habilidade.DoesNotExist:
        return Response({'Mensagem': 'Registro não encontrado'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = Personagem_Habilidade_Serializer(ph)
        return Response(serializer.data)

    elif request.method == 'DELETE':
        ph.delete()
        return Response({'Mensagem': 'Personagem-Habilidade deletado com sucesso'})

@api_view(['PUT', 'PATCH'])
def atualizar_personagem_habilidade(request, id):
    try:
        ph = Personagem_Habilidade.objects.get(pk=id)
    except Personagem_Habilidade.DoesNotExist:
        return Response({'Mensagem': 'Registro não encontrado'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'PUT':
        serializer = Personagem_Habilidade_Serializer(ph, data=request.data)
    else:
        serializer = Personagem_Habilidade_Serializer(ph, data=request.data, partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response({"Mensagem": "Registro atualizado com sucesso"})

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

