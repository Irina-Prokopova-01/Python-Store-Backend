from rest_framework.serializers import ModelSerializer

from users.models import User


class UserSerializer(ModelSerializer):
    """Сериализатор пользователя."""

    class Meta:
        model = User
        fields = ['id', 'email', 'password', 'phone_number', 'avatar', 'city', 'first_name', 'last_name']
        extra_kwargs = {'password': {'write_only': True}}