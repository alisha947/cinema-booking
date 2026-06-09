from django.urls import path
from . import views

urlpatterns = [
    path('', views.movies_view, name='movies'),
    path('<int:movie_id>/', views.movie_detail, name='movie_detail'),
    path('toggle-favorite/<int:movie_id>/', views.toggle_favorite, name='toggle_favorite'),
]
