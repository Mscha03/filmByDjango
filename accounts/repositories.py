from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token


class UserRepository:
    def username_exists(self, username):
        return User.objects.filter(username=username).exists()

    def email_exists(self, email):
        return User.objects.filter(email=email).exists()

    def create_user(self, username, email, password):
        return User.objects.create_user(username=username, email=email, password=password)

    def authenticate(self, username, password):
        """اگه رمز عبور درست بود، User رو برمی‌گردونه؛ وگرنه None."""
        return authenticate(username=username, password=password)


class TokenRepository:
    def get_or_create_token(self, user):
        token, _created = Token.objects.get_or_create(user=user)
        return token.key
