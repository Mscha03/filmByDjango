"""
View های سنتی جنگو (نه API) که مستقیم از لایه‌ی service می‌خونن و توی یک
Template رندر می‌کنن. این View ها داده‌ی اولیه‌ی صفحه رو از دیتابیس می‌خونن؛
تعامل آنی (لایک/دیسلایک/کامنت/علاقه‌مندی) از طریق جاوااسکریپت و API انجام
می‌شه تا وقتی کاربر با توکن لاگین کرده باشه، بدون رفرش صفحه به‌روزرسانی بشه.
"""
from django.http import Http404
from django.shortcuts import render

from .services import MovieNotFoundError, MovieService

movie_service = MovieService()


def movie_list_page(request):
    user_id = request.user.id if request.user.is_authenticated else None
    movies = movie_service.list_movies(user_id=user_id)
    return render(request, 'movies/home.html', {'movies': movies})


def movie_detail_page(request, movie_id):
    user_id = request.user.id if request.user.is_authenticated else None
    try:
        movie = movie_service.get_movie_detail(movie_id, user_id=user_id)
    except MovieNotFoundError:
        raise Http404('فیلمی با این شناسه پیدا نشد.')
    return render(request, 'movies/movie_detail.html', {'movie': movie})
