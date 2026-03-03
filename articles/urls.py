from django.contrib import admin
from django.urls import path
from django.urls import include
from .views import ArticleView
from . import views
from .views import EditAuthorView

urlpatterns = [
    path('', ArticleView.as_view(), name="articlelist"),  # Lista principal
    path('all/', views.ArticleListView.as_view(), name="all_articles"),  # Todos los artículos
    path('new/', views.NewArticleForm.as_view(), name="new_article"),  # Crear nuevo
    path('<int:pk>/', views.ArticleDetailView.as_view(), name="article_detail"),  # Detalle
    path('edit/<int:id>/', views.EditArticleView.as_view(), name="edit_article"),  # Editar
    path("author/edit/<int:id>/", EditAuthorView.as_view(), name="edit_author"),

]
