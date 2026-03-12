from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['email', 'phone', 'password']

    def validate(self, data):
        if not data.get('email') and not data.get('phone'):
            raise serializers.ValidationError("Email or phone is required")
        return data

    def create(self, validated_data):
        email = validated_data.get('email')
        phone = validated_data.get('phone')
        password = validated_data['password']

        username = email if email else phone 
        user = User.objects.create_user(
            username=username,
            email=email,
            phone=phone,
            password=password
        )
        return user


class LoginSerializer(serializers.Serializer):
    identifier = serializers.CharField()
    password = serializers.CharField(write_only=True)