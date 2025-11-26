from django.urls import path
from .views import obra_pegar_deletar, atualizar_obra, ator_dublador_pegar_deletar, atualizar_ator_dublador, personagem_pegar_deletar, atualizar_personagem, habilidade_pegar_deletar, atualizar_habilidade, relacionamento_pegar_deletar, atualizar_relacionamento, personagem_habilidade_pegar_deletar, atualizar_personagem_habilidade
    
urlpatterns = [ #obra
    path('obra/<int:id>/pegar-deletar/', obra_pegar_deletar, name='obra_detalhe'),
    path('obra/<int:id>/atualizar/', atualizar_obra, name='atualizar_obra'),

#atorD
    path('ator_dublador/<int:id>/pegar-deletar/', ator_dublador_pegar_deletar, name='ator_dublador_detalhe'),
    path('ator_dublador/<int:id>/atualizar/', atualizar_ator_dublador, name='atualizar_ator_dublador'),

#personagem
    path('personagem/<int:id>/pegar-deletar/', personagem_pegar_deletar, name='personagem_detalhe'),
    path('personagem/<int:id>/atualizar/', atualizar_personagem, name='atualizar_personagem'),

#habilidade
    path('habilidade/<int:id>/pegar-deletar/', habilidade_pegar_deletar, name='habilidade_detalhe'),
    path('habilidade/<int:id>/atualizar/', atualizar_habilidade, name='atualizar_habilidade'),

#relacionamento
    path('relacionamento/<int:id>/pegar-deletar/', relacionamento_pegar_deletar, name='relacionamento_detalhe'),
    path('relacionamento/<int:id>/atualizar/', atualizar_relacionamento, name='atualizar_relacionamento'),

#personagem_habilidade
    path('personagem_habilidade/<int:id>/pegar-deletar/', personagem_habilidade_pegar_deletar, name='personagem_habilidade_detalhe'),
    path('personagem_habilidade/<int:id>/atualizar/', atualizar_personagem_habilidade, name='atualizar_personagem_habilidade'),
]
