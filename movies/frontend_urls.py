from django.urls import path

from . import views

app_name = 'movies'

urlpatterns = [
    path('', views.movie_list_page, name='home'),
    path('movies/<int:movie_id>/', views.movie_detail_page, name='movie-detail'),
]
