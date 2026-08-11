"""
یک View سنتی جنگو (نه API) که مستقیم از سرویس/دیتابیس می‌خونه و توی یک
Template رندر می‌کنه. طبق فایل راهنمای دوره این بخش الزامیه:
«حداقل یک View و یک Template که داده رو از دیتابیس بخونه، نه اینکه داده
مستقیم توی HTML نوشته شده باشه».

تجربه‌ی اصلی و تعاملی سایت (لایک/دیسلایک آنی، کامنت، علاقه‌مندی) در فرانت‌اند
جدا (پوشه‌ی frontend/) با جاوااسکریپت و از طریق API انجام می‌شه؛ این صفحه فقط
یه نمای ساده و سمت-سرور از همون داده‌هاست.
"""
from django.shortcuts import render

from .services import MovieService

movie_service = MovieService()


def movie_list_page(request):
    user_id = request.user.id if request.user.is_authenticated else None
    movies = movie_service.list_movies(user_id=user_id)
    return render(request, 'movies/home.html', {'movies': movies})
