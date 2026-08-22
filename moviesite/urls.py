from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # صفحات فرانت‌اند (Template های جنگو، سمت-سرور، متصل به دیتابیس از طریق service layer)
    path('', include('movies.frontend_urls')),
    path('', include('accounts.frontend_urls')),

    # API ها - همه‌ی عملیات آنی (لایک/دیسلایک/کامنت/علاقه‌مندی/ورود/ثبت‌نام) از این‌جا میاد
    path('api/movies/', include('movies.urls')),
    path('api/auth/', include('accounts.urls')),
]
