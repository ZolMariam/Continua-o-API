from django.db import models

# Create your models here.

class Obra(models.Model):
    tipo_choises = [
        ('Anime',  'ANIME'),
        ('Filme', 'FILME'),
        ('Serie', 'SERIE'),
        ('Livro', 'LIVRO')
    ]
    
    titulo = models.CharField(max_length=100)
    tipo = models.CharField(max_length=5, choices=tipo_choises)
    ano_lancamento= models.DateField(null=True, blank=True)
    estudio_produtora = models.CharField(max_length=100)
    
    def __str__(self):
        return f'{self.titulo}'
    
class AtorDublador(models.Model):
    nome = models.CharField(max_length=100)
    nacionalidade = models.CharField(max_length=50)
    data_nascimento = models.DateField()
    
    def __str__(self):
        return f'{self.nome}'
    
class Personagem(models.Model):
    genero_choices = [
        ('F', 'Femenino'),
        ('M', 'Masculino'),
        ('O', 'Outro')
    ]
    nome = models.CharField(max_length=100)
    idade = models.PositiveIntegerField() #positive obliga al numero ser positivo (solo digitar numeros positivos)
    genero = models.CharField(max_length=1, choices=genero_choices)
    especie = models.CharField(max_length=50)
    descripcao = models.TextField()
    ator_dublador = models.ForeignKey(AtorDublador, on_delete=models.SET_NULL, null=True)  #Si se elimina el actor doblador existe la obra pero se elimina solo actor doblador
    obra = models.ForeignKey(Obra, on_delete=models.CASCADE) #si se elimina el actor se elimina la obra tambien (cascade)
    
    def __str__(self):
        return f'{self.nome}, {self.ator_dublador}'
    
class Relacionamento(models.Model):
    TIPO_RELACIONAMENTO_CHOICES = [
        ('RF', 'RELACIONAMENTO FAMILIAR'),
        ('RA', 'RELACIONAMENTO AMOROSO'),
        ('RAZ', 'RELACIONAMENTO DE AMIZADE'),
        ('RP', 'RELACIONAMENTO PROFISSIONAL')
    ]
 
    personagem1 = models.ForeignKey(Personagem, on_delete=models.SET_NULL, null=True, related_name='personagem1')
    personagem2 = models.ForeignKey(Personagem, on_delete=models.SET_NULL, null=True, related_name='personagem2')
    tipo_relacionamento = models.CharField(max_length=3, choices=TIPO_RELACIONAMENTO_CHOICES)
 
    def __str__(self):
        return f'{self.personagem1} - {self.personagem2} : {self.tipo_relacionamento}'

class Habilidade(models.Model):
    nome = models.CharField(max_length= 100)
    descricao = models.CharField(max_length=100)
    
    def __str__(self):
        return f'{self.nome}\n{self.descricao}'
    
class Personagem_Habilidade(models.Model):
    personagem= models.ForeignKey(Personagem, on_delete=models.CASCADE)
    habilidade = models.ForeignKey(Habilidade, on_delete=models.CASCADE)

    
    

    
