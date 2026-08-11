from .dtos import AuthResultDTO
from .repositories import TokenRepository, UserRepository


class UsernameTakenError(Exception):
    pass


class EmailTakenError(Exception):
    pass


class InvalidCredentialsError(Exception):
    pass


class AuthService:
    def __init__(self):
        self.user_repo = UserRepository()
        self.token_repo = TokenRepository()

    def register(self, username, email, password):
        if self.user_repo.username_exists(username):
            raise UsernameTakenError('این نام کاربری قبلاً گرفته شده.')
        if email and self.user_repo.email_exists(email):
            raise EmailTakenError('این ایمیل قبلاً ثبت شده.')

        user = self.user_repo.create_user(username, email, password)
        token = self.token_repo.get_or_create_token(user)

        return AuthResultDTO(user_id=user.id, username=user.username, email=user.email, token=token)

    def login(self, username, password):
        user = self.user_repo.authenticate(username, password)
        if user is None:
            raise InvalidCredentialsError('نام کاربری یا رمز عبور اشتباهه.')

        token = self.token_repo.get_or_create_token(user)
        return AuthResultDTO(user_id=user.id, username=user.username, email=user.email, token=token)
