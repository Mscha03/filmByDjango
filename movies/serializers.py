"""
لایه‌ی Serializer (فقط برای API؛ نه ORM، نه منطق تجاری).

این سریالایزرها روی شیءهای DTO کار می‌کنن (نه مستقیم روی Model)، یعنی حتی اگه
ساختار دیتابیس عوض بشه، تا وقتی DTO ثابت بمونه، لایه‌ی API دست‌نخورده می‌مونه.
همچنین برای اعتبارسنجی ورودی کاربر (مثل ثبت کامنت یا لایک/دیس‌لایک) استفاده می‌شن.
"""
from rest_framework import serializers

from .models import Reaction


class CommentOutputSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    username = serializers.CharField()
    text = serializers.CharField()
    created_at = serializers.DateTimeField()


class MovieListItemSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField()
    release_year = serializers.IntegerField()
    genre = serializers.CharField()
    poster_url = serializers.CharField(allow_blank=True)
    likes_count = serializers.IntegerField()
    dislikes_count = serializers.IntegerField()
    user_reaction = serializers.CharField(allow_null=True)


class MovieDetailSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    title = serializers.CharField()
    release_year = serializers.IntegerField()
    genre = serializers.CharField()
    director = serializers.CharField()
    description = serializers.CharField()
    poster_url = serializers.CharField(allow_blank=True)
    likes_count = serializers.IntegerField()
    dislikes_count = serializers.IntegerField()
    user_reaction = serializers.CharField(allow_null=True)
    is_favorited = serializers.BooleanField()
    comments = CommentOutputSerializer(many=True)


class ReactionResultSerializer(serializers.Serializer):
    movie_id = serializers.IntegerField()
    likes_count = serializers.IntegerField()
    dislikes_count = serializers.IntegerField()
    user_reaction = serializers.CharField(allow_null=True)


class FavoriteResultSerializer(serializers.Serializer):
    movie_id = serializers.IntegerField()
    is_favorited = serializers.BooleanField()


# --- ورودی‌های کاربر ---

class ReactionInputSerializer(serializers.Serializer):
    reaction_type = serializers.ChoiceField(choices=[Reaction.LIKE, Reaction.DISLIKE])


class CommentInputSerializer(serializers.Serializer):
    text = serializers.CharField(max_length=1000, allow_blank=False, trim_whitespace=True)
