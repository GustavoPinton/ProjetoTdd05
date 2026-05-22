from django.urls import path
# Importa todas as funções de views necessárias para as rotas
from core.views import login, logout, home, listar_links, criar_link, editar_link, remover_link

urlpatterns = [
    # Rotas de Autenticação e Home que você já tinha
    path('login/', login, name='login'),
    path('logout/', logout, name='logout'),
    path('index/', home, name='index'),
    path('', home, name='home'),
    
    # --- NOVAS ROTAS DO CRUD DE LINKS ADICIONADAS ABAIXO ---
    path('links/', listar_links, name='listar_links'),
    path('links/novo/', criar_link, name='criar_link'),
    path('links/editar/<int:id>/', editar_link, name='editar_link'),
    path('links/remover/<int:id>/', remover_link, name='remover_link'),
]