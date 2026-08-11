"""
لایه‌ی DTO (Data Transfer Object).

این کلاس‌ها هیچ وابستگی‌ای به ORM جنگو ندارن؛ فقط داده رو حمل می‌کنن.
لایه‌ی service این DTO ها رو می‌سازه و به لایه‌ی API/serializer تحویل می‌ده،
تا لایه‌ی API هیچ‌وقت مستقیم با Model کار نکنه.
"""
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional


@dataclass
class CommentDTO:
    id: int
    username: str
    text: str
    created_at: datetime


@dataclass
class MovieListItemDTO:
    """داده‌ای که در صفحه‌ی لیست فیلم‌ها لازمه (سبک، بدون خلاصه‌ی کامل داستان)."""
    id: int
    title: str
    release_year: int
    genre: str
    poster_url: str
    likes_count: int
    dislikes_count: int
    user_reaction: Optional[str]  # 'like' | 'dislike' | None


@dataclass
class MovieDetailDTO:
    """داده‌ی کامل صفحه‌ی جزئیات فیلم."""
    id: int
    title: str
    release_year: int
    genre: str
    director: str
    description: str
    poster_url: str
    likes_count: int
    dislikes_count: int
    user_reaction: Optional[str]
    is_favorited: bool
    comments: List[CommentDTO] = field(default_factory=list)


@dataclass
class ReactionResultDTO:
    """خروجی عملیات لایک/دیس‌لایک، برای به‌روزرسانی آنی رابط کاربری."""
    movie_id: int
    likes_count: int
    dislikes_count: int
    user_reaction: Optional[str]


@dataclass
class FavoriteResultDTO:
    movie_id: int
    is_favorited: bool
