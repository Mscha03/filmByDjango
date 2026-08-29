"""
لایه‌ی Model (تنها لایه‌ای که مستقیم با ORM جنگو کار می‌کنه).
هیچ منطق تجاری‌ای اینجا نیست؛ فقط ساختار داده و محدودیت‌های دیتابیسی.
"""
from django.conf import settings
from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=200, verbose_name='نام فیلم')
    release_year = models.PositiveIntegerField(verbose_name='سال تولید')
    genre = models.CharField(max_length=100, verbose_name='ژانر')
    director = models.CharField(max_length=150, verbose_name='کارگردان')
    summary = models.CharField(
        max_length=300,
        verbose_name='معرفی کوتاه',
        help_text='یک خط توضیح که در لیست فیلم‌ها نشون داده می‌شه.',
    )
    description = models.TextField(
        verbose_name='خلاصه‌ی داستان کامل',
        help_text='توضیح کامل که فقط در صفحه‌ی جزئیات فیلم نشون داده می‌شه.',
    )
    poster = models.ImageField(
        upload_to='posters/%Y/%m/',
        blank=True,
        null=True,
        verbose_name='پوستر فیلم'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'فیلم'
        verbose_name_plural = 'فیلم‌ها'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.title} ({self.release_year})'


class Comment(models.Model):
    movie = models.ForeignKey(
        Movie, on_delete=models.CASCADE, related_name='comments'
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='comments'
    )
    text = models.TextField(max_length=1000, verbose_name='متن کامنت')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'کامنت'
        verbose_name_plural = 'کامنت‌ها'
        ordering = ['-created_at']

    def __str__(self):
        return f'کامنت {self.user} روی {self.movie}'


class Reaction(models.Model):
    """لایک یا دیس‌لایک یک کاربر روی یک فیلم. هر کاربر فقط یک واکنش فعال روی هر فیلم داره."""

    LIKE = 'like'
    DISLIKE = 'dislike'
    REACTION_CHOICES = [(LIKE, 'لایک'), (DISLIKE, 'دیس‌لایک')]

    movie = models.ForeignKey(
        Movie, on_delete=models.CASCADE, related_name='reactions'
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reactions'
    )
    reaction_type = models.CharField(max_length=10, choices=REACTION_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'واکنش'
        verbose_name_plural = 'واکنش‌ها'
        constraints = [
            models.UniqueConstraint(
                fields=['movie', 'user'], name='unique_reaction_per_user_per_movie'
            )
        ]

    def __str__(self):
        return f'{self.user} -> {self.reaction_type} -> {self.movie}'


class Favorite(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='favorites'
    )
    movie = models.ForeignKey(
        Movie, on_delete=models.CASCADE, related_name='favorited_by'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'علاقه‌مندی'
        verbose_name_plural = 'علاقه‌مندی‌ها'
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'movie'], name='unique_favorite_per_user_per_movie'
            )
        ]

    def __str__(self):
        return f'{self.user} <3 {self.movie}'
