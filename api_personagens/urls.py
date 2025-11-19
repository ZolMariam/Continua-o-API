from django.urls import path
from .views import obra_detalhe

urlpatterns = [
    path('obra/<int:id>/', obra_detalhe, name='obra_detalhe')
]