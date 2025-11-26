from django.contrib import admin
from .models import Obra, AtorDublador, Personagem, Habilidade, Personagem_Habilidade, Relacionamento 

# Register your models here.

admin.site.register(Obra)
admin.site.register(AtorDublador)
admin.site.register(Personagem)
admin.site.register(Habilidade)
admin.site.register(Personagem_Habilidade)
admin.site.register(Relacionamento)

