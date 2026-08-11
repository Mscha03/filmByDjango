from django.urls import path

from . import api_views

app_name = 'movies_api'

urlpatterns = [
    path('', api_views.MovieListView.as_view(), name='movie-list'),
    path('favorites/mine/', api_views.MyFavoritesView.as_view(), name='my-favorites'),
    path('<int:movie_id>/', api_views.MovieDetailView.as_view(), name='movie-detail'),
    path('<int:movie_id>/reactions/', api_views.MovieReactionView.as_view(), name='movie-reaction'),
    path('<int:movie_id>/favorite/', api_views.MovieFavoriteView.as_view(), name='movie-favorite'),
    path('<int:movie_id>/comments/', api_views.MovieCommentListView.as_view(), name='movie-comments'),
]
