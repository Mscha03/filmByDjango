"""
لایه‌ی Repository.

تنها جایی که مستقیم با QuerySet ها و ORM جنگو کار می‌کنه.
لایه‌ی service هیچ‌وقت مستقیم به models.objects دسترسی نداره؛ همیشه از این کلاس‌ها
عبور می‌کنه. این جداسازی باعث می‌شه اگه فردا بخوایم منبع داده رو عوض کنیم
(مثلاً کش یا دیتابیس دیگه)، فقط همین فایل تغییر کنه.
"""
from django.db.models import Count, Q

from .models import Comment, Favorite, Movie, Reaction


class MovieRepository:
    def get_queryset_with_counts(self):
        """همه‌ی فیلم‌ها به همراه تعداد لایک/دیس‌لایک (محاسبه‌شده در سطح دیتابیس)."""
        return Movie.objects.annotate(
            likes_count=Count('reactions', filter=Q(reactions__reaction_type=Reaction.LIKE)),
            dislikes_count=Count('reactions', filter=Q(reactions__reaction_type=Reaction.DISLIKE)),
        )

    def get_all(self):
        return self.get_queryset_with_counts().order_by('-created_at')

    def get_by_id(self, movie_id):
        return self.get_queryset_with_counts().filter(id=movie_id).first()

    def exists(self, movie_id):
        return Movie.objects.filter(id=movie_id).exists()


class ReactionRepository:
    def get_user_reaction(self, movie_id, user_id):
        if not user_id:
            return None
        reaction = Reaction.objects.filter(movie_id=movie_id, user_id=user_id).first()
        return reaction.reaction_type if reaction else None

    def get_user_reactions_map(self, movie_ids, user_id):
        """برای صفحه‌ی لیست: نقشه‌ی {movie_id: reaction_type} برای کاربر لاگین‌کرده."""
        if not user_id:
            return {}
        rows = Reaction.objects.filter(
            movie_id__in=movie_ids, user_id=user_id
        ).values('movie_id', 'reaction_type')
        return {row['movie_id']: row['reaction_type'] for row in rows}

    def set_reaction(self, movie_id, user_id, reaction_type):
        """
        اگه واکنش قبلی با همین نوع بود -> حذفش می‌کنه (لغو لایک/دیس‌لایک).
        اگه واکنش قبلی نوع دیگه‌ای بود -> نوعش رو عوض می‌کنه.
        اگه واکنشی نبود -> واکنش جدید می‌سازه.
        """
        existing = Reaction.objects.filter(movie_id=movie_id, user_id=user_id).first()
        if existing and existing.reaction_type == reaction_type:
            existing.delete()
            return None
        if existing:
            existing.reaction_type = reaction_type
            existing.save(update_fields=['reaction_type'])
            return reaction_type
        Reaction.objects.create(
            movie_id=movie_id, user_id=user_id, reaction_type=reaction_type
        )
        return reaction_type


class FavoriteRepository:
    def is_favorited(self, movie_id, user_id):
        if not user_id:
            return False
        return Favorite.objects.filter(movie_id=movie_id, user_id=user_id).exists()

    def get_user_favorite_ids(self, user_id):
        if not user_id:
            return set()
        return set(
            Favorite.objects.filter(user_id=user_id).values_list('movie_id', flat=True)
        )

    def toggle(self, movie_id, user_id):
        favorite = Favorite.objects.filter(movie_id=movie_id, user_id=user_id).first()
        if favorite:
            favorite.delete()
            return False
        Favorite.objects.create(movie_id=movie_id, user_id=user_id)
        return True

    def get_user_favorites(self, user_id):
        return Favorite.objects.filter(user_id=user_id).select_related('movie')


class CommentRepository:
    def get_for_movie(self, movie_id):
        return (
            Comment.objects.filter(movie_id=movie_id)
            .select_related('user')
            .order_by('-created_at')
        )

    def create(self, movie_id, user_id, text):
        return Comment.objects.create(movie_id=movie_id, user_id=user_id, text=text)
