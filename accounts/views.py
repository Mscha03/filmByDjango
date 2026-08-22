"""
View های سنتی جنگو برای صفحات ورود و ثبت‌نام.

خودِ عملیات ورود/ثبت‌نام (اعتبارسنجی، ساخت کاربر، صدور توکن) کاملاً از طریق
API (accounts/api_views.py) و با جاوااسکریپت سمت کلاینت انجام می‌شه؛ این View ها
فقط قالب (Template) صفحه رو رندر می‌کنن.
"""
from django.shortcuts import render


def login_page(request):
    return render(request, 'accounts/login.html')


def register_page(request):
    return render(request, 'accounts/register.html')
