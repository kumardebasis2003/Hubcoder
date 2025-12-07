from rest_framework import serializers
from .models import User

class SignupSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='name', required=True)
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['user_name', 'email', 'mobile', 'password']

    def create(self, validated_data):
        name = validated_data.pop('name')
        password = validated_data.pop('password')
        email = validated_data.get('email')
        mobile = validated_data.get('mobile')

        user = User.objects.create_user(email=email, name=name, mobile=mobile, password=password)
        return user


class OTPVerifySerializer(serializers.Serializer):
    mobile = serializers.CharField()
    otp = serializers.CharField()


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()
