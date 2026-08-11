from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import AuthResultSerializer, LoginInputSerializer, RegisterInputSerializer
from .services import AuthService, EmailTakenError, InvalidCredentialsError, UsernameTakenError

auth_service = AuthService()


class RegisterView(APIView):
    """POST /api/auth/register/  body: {username, email(اختیاری), password}"""

    def post(self, request):
        input_serializer = RegisterInputSerializer(data=request.data)
        input_serializer.is_valid(raise_exception=True)
        data = input_serializer.validated_data

        try:
            result = auth_service.register(
                username=data['username'], email=data.get('email', ''), password=data['password']
            )
        except (UsernameTakenError, EmailTakenError) as exc:
            return Response({'detail': str(exc)}, status=status.HTTP_400_BAD_REQUEST)

        return Response(AuthResultSerializer(result).data, status=status.HTTP_201_CREATED)


class LoginView(APIView):
    """POST /api/auth/login/  body: {username, password}"""

    def post(self, request):
        input_serializer = LoginInputSerializer(data=request.data)
        input_serializer.is_valid(raise_exception=True)
        data = input_serializer.validated_data

        try:
            result = auth_service.login(username=data['username'], password=data['password'])
        except InvalidCredentialsError as exc:
            return Response({'detail': str(exc)}, status=status.HTTP_401_UNAUTHORIZED)

        return Response(AuthResultSerializer(result).data)
