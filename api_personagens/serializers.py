from .models import Obra, AtorDublador, Personagem, Relacionamento, Personagem_Habilidade, Habilidade
from rest_framework import serializers


class AtorDubladorSerializer(serializers.ModelSerializer):
    class Meta:
        model = AtorDublador
        fields = '__all__'
        read_only_fields = ['id']
        
class ObraSerializer(serializers.ModelSerializer):
    class Meta:
        model = Obra
        fields = '__all__'
        read_only_fields = ['id']
        
class PersonagemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Personagem
        fields = '__all__'
        read_only_fields = ['id']
        
class RelacionamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Relacionamento
        fields = '__all__'
        read_only_fields =['id']
        
class Personagem_Habilidade_Serializer(serializers.ModelSerializer):
    class Meta:
        model = Personagem_Habilidade
        fields ='__all__'
        read_only_fields = ['id']
        
class HabilidadeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habilidade
        fields = '__all__'
        read_ony_fields = ['id']
        