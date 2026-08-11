"""
لایه‌ی API (View).

این View ها فقط سه کار می‌کنن: ورودی رو اعتبارسنجی کنن، لایه‌ی service رو صدا
بزنن، و خروجی DTO رو سریالایز کنن. هیچ منطق تجاری یا کوئری دیتابیسی اینجا نیست.
"""
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import (
    CommentInputSerializer,
    CommentOutputSerializer,
    FavoriteResultSerializer,
    MovieDetailSerializer,
    MovieListItemSerializer,
    ReactionInputSerializer,
    ReactionResultSerializer,
)
from .services import MovieNotFoundError, MovieService

movie_service = MovieService()


def _current_user_id(request):
    return request.user.id if request.user and request.user.is_authenticated else None


class MovieListView(APIView):
    """GET /api/movies/  -> لیست همه‌ی فیلم‌ها با تعداد لایک/دیس‌لایک آنی."""

    def get(self, request):
        dtos = movie_service.list_movies(user_id=_current_user_id(request))
        serializer = MovieListItemSerializer(dtos, many=True)
        return Response(serializer.data)


class MovieDetailView(APIView):
    """GET /api/movies/<id>/  -> جزئیات کامل فیلم به‌همراه کامنت‌ها."""

    def get(self, request, movie_id):
        try:
            dto = movie_service.get_movie_detail(movie_id, user_id=_current_user_id(request))
        except MovieNotFoundError:
            return Response({'detail': 'فیلم پیدا نشد.'}, status=status.HTTP_404_NOT_FOUND)
        serializer = MovieDetailSerializer(dto)
        return Response(serializer.data)


class MovieReactionView(APIView):
    """POST /api/movies/<id>/reactions/  body: {"reaction_type": "like" | "dislike"}"""

    permission_classes = [IsAuthenticated]

    def post(self, request, movie_id):
        input_serializer = ReactionInputSerializer(data=request.data)
        input_serializer.is_valid(raise_exception=True)

        try:
            dto = movie_service.react_to_movie(
                movie_id=movie_id,
                user_id=request.user.id,
                reaction_type=input_serializer.validated_data['reaction_type'],
            )
        except MovieNotFoundError:
            return Response({'detail': 'فیلم پیدا نشد.'}, status=status.HTTP_404_NOT_FOUND)

        return Response(ReactionResultSerializer(dto).data)


class MovieFavoriteView(APIView):
    """POST /api/movies/<id>/favorite/  -> toggle (اگه بود حذف، نبود اضافه)."""

    permission_classes = [IsAuthenticated]

    def post(self, request, movie_id):
        try:
            dto = movie_service.toggle_favorite(movie_id=movie_id, user_id=request.user.id)
        except MovieNotFoundError:
            return Response({'detail': 'فیلم پیدا نشد.'}, status=status.HTTP_404_NOT_FOUND)

        return Response(FavoriteResultSerializer(dto).data)


class MovieCommentListView(APIView):
    """GET برای گرفتن کامنت‌ها (اختیاری چون در جزئیات فیلم هم هست)، POST برای ثبت کامنت جدید."""

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsAuthenticated()]
        return []

    def get(self, request, movie_id):
        try:
            dtos = movie_service.list_comments(movie_id)
        except MovieNotFoundError:
            return Response({'detail': 'فیلم پیدا نشد.'}, status=status.HTTP_404_NOT_FOUND)
        return Response(CommentOutputSerializer(dtos, many=True).data)

    def post(self, request, movie_id):
        input_serializer = CommentInputSerializer(data=request.data)
        input_serializer.is_valid(raise_exception=True)

        try:
            dto = movie_service.add_comment(
                movie_id=movie_id,
                user_id=request.user.id,
                text=input_serializer.validated_data['text'],
            )
        except MovieNotFoundError:
            return Response({'detail': 'فیلم پیدا نشد.'}, status=status.HTTP_404_NOT_FOUND)

        return Response(CommentOutputSerializer(dto).data, status=status.HTTP_201_CREATED)


class MyFavoritesView(APIView):
    """GET /api/movies/favorites/mine/ -> لیست فیلم‌های مورد علاقه‌ی کاربر لاگین‌کرده."""

    permission_classes = [IsAuthenticated]

    def get(self, request):
        dtos = movie_service.list_user_favorites(user_id=request.user.id)
        serializer = MovieListItemSerializer(dtos, many=True)
        return Response(serializer.data)
