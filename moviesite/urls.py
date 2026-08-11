from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # صفحه‌ی سنتی جنگو (View + Template که مستقیم از دیتابیس می‌خونه)
    # این صفحه برای پوشش الزام «حداقل یک View و Template متصل به دیتابیس»ه.
    path('', include('movies.frontend_urls')),

    # API ها - همه‌ی منطق واقعی و آنی پروژه (لایک/دیسلایک/کامنت/علاقه‌مندی) از این‌جا میاد
    path('api/movies/', include('movies.urls')),
    path('api/auth/', include('accounts.urls')),
]
