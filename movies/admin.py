from django.contrib import admin

from .models import Comment, Favorite, Movie, Reaction


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'release_year', 'genre', 'director', 'created_at')
    list_filter = ('genre', 'release_year')
    search_fields = ('title', 'director', 'genre')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('movie', 'user', 'created_at')
    search_fields = ('text',)


@admin.register(Reaction)
class ReactionAdmin(admin.ModelAdmin):
    list_display = ('movie', 'user', 'reaction_type', 'created_at')
    list_filter = ('reaction_type',)


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'movie', 'created_at')
