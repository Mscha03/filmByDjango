"""
لایه‌ی Service (منطق تجاری).

این کلاس‌ها Repository ها رو صدا می‌زنن، منطق تجاری رو پیاده می‌کنن و در نهایت
DTO برمی‌گردونن. لایه‌ی API (views) فقط با این لایه کار می‌کنه، نه مستقیم با
Repository یا Model.
"""
from .dtos import (
    CommentDTO,
    FavoriteResultDTO,
    MovieDetailDTO,
    MovieListItemDTO,
    ReactionResultDTO,
)
from .repositories import (
    CommentRepository,
    FavoriteRepository,
    MovieRepository,
    ReactionRepository,
)


class MovieNotFoundError(Exception):
    pass


class MovieService:
    def __init__(self):
        self.movie_repo = MovieRepository()
        self.reaction_repo = ReactionRepository()
        self.favorite_repo = FavoriteRepository()
        self.comment_repo = CommentRepository()

    def list_movies(self, user_id=None):
        movies = self.movie_repo.get_all()
        movie_ids = [m.id for m in movies]
        reactions_map = self.reaction_repo.get_user_reactions_map(movie_ids, user_id)

        return [
            MovieListItemDTO(
                id=movie.id,
                title=movie.title,
                release_year=movie.release_year,
                genre=movie.genre,
                poster_url=movie.poster_url,
                likes_count=movie.likes_count,
                dislikes_count=movie.dislikes_count,
                user_reaction=reactions_map.get(movie.id),
            )
            for movie in movies
        ]

    def get_movie_detail(self, movie_id, user_id=None):
        movie = self.movie_repo.get_by_id(movie_id)
        if movie is None:
            raise MovieNotFoundError(f'فیلمی با شناسه‌ی {movie_id} پیدا نشد.')

        user_reaction = self.reaction_repo.get_user_reaction(movie_id, user_id)
        is_favorited = self.favorite_repo.is_favorited(movie_id, user_id)

        comments = [
            CommentDTO(
                id=c.id,
                username=c.user.username,
                text=c.text,
                created_at=c.created_at,
            )
            for c in self.comment_repo.get_for_movie(movie_id)
        ]

        return MovieDetailDTO(
            id=movie.id,
            title=movie.title,
            release_year=movie.release_year,
            genre=movie.genre,
            director=movie.director,
            description=movie.description,
            poster_url=movie.poster_url,
            likes_count=movie.likes_count,
            dislikes_count=movie.dislikes_count,
            user_reaction=user_reaction,
            is_favorited=is_favorited,
            comments=comments,
        )

    def react_to_movie(self, movie_id, user_id, reaction_type):
        if not self.movie_repo.exists(movie_id):
            raise MovieNotFoundError(f'فیلمی با شناسه‌ی {movie_id} پیدا نشد.')

        self.reaction_repo.set_reaction(movie_id, user_id, reaction_type)

        # بعد از تغییر، شمارش‌ها رو تازه از دیتابیس می‌خونیم تا عدد همیشه دقیق باشه
        movie = self.movie_repo.get_by_id(movie_id)
        user_reaction = self.reaction_repo.get_user_reaction(movie_id, user_id)

        return ReactionResultDTO(
            movie_id=movie_id,
            likes_count=movie.likes_count,
            dislikes_count=movie.dislikes_count,
            user_reaction=user_reaction,
        )

    def toggle_favorite(self, movie_id, user_id):
        if not self.movie_repo.exists(movie_id):
            raise MovieNotFoundError(f'فیلمی با شناسه‌ی {movie_id} پیدا نشد.')

        is_favorited = self.favorite_repo.toggle(movie_id, user_id)
        return FavoriteResultDTO(movie_id=movie_id, is_favorited=is_favorited)

    def list_comments(self, movie_id):
        if not self.movie_repo.exists(movie_id):
            raise MovieNotFoundError(f'فیلمی با شناسه‌ی {movie_id} پیدا نشد.')

        return [
            CommentDTO(id=c.id, username=c.user.username, text=c.text, created_at=c.created_at)
            for c in self.comment_repo.get_for_movie(movie_id)
        ]

    def add_comment(self, movie_id, user_id, text):
        if not self.movie_repo.exists(movie_id):
            raise MovieNotFoundError(f'فیلمی با شناسه‌ی {movie_id} پیدا نشد.')

        comment = self.comment_repo.create(movie_id, user_id, text)
        return CommentDTO(
            id=comment.id,
            username=comment.user.username,
            text=comment.text,
            created_at=comment.created_at,
        )

    def list_user_favorites(self, user_id):
        favorites = self.favorite_repo.get_user_favorites(user_id)
        movie_ids = [f.movie_id for f in favorites]
        reactions_map = self.reaction_repo.get_user_reactions_map(movie_ids, user_id)

        result = []
        for fav in favorites:
            movie = fav.movie
            # شمارش لایک/دیس‌لایک رو از repository اصلی (با annotate) دوباره می‌گیریم
            movie_with_counts = self.movie_repo.get_by_id(movie.id)
            result.append(
                MovieListItemDTO(
                    id=movie.id,
                    title=movie.title,
                    release_year=movie.release_year,
                    genre=movie.genre,
                    poster_url=movie.poster_url,
                    likes_count=movie_with_counts.likes_count,
                    dislikes_count=movie_with_counts.dislikes_count,
                    user_reaction=reactions_map.get(movie.id),
                )
            )
        return result
