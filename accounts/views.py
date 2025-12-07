# accounts/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .serializers import SignupSerializer, LoginSerializer


class SignupView(APIView):
    permission_classes = [AllowAny]

    @swagger_auto_schema(
        request_body=SignupSerializer,
        responses={
            201: openapi.Response(
                description="User created successfully",
                examples={
                    "application/json": {
                        "message": "User created successfully",
                        "user": {
                            "id": "1",
                            "name": "John Doe",
                            "email": "john@example.com",
                            "mobile": "1234567890"
                        }
                    }
                }
            ),
            400: "Bad Request"
        }
    )
    def post(self, request):
        serializer = SignupSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({
                "message": "User created successfully",
                "user": {
                    "id": str(user.id),
                    "name": user.name,
                    "email": user.email,
                    "mobile": user.mobile
                }
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(APIView):
    permission_classes = [AllowAny]

    @swagger_auto_schema(
        request_body=LoginSerializer,
        responses={
            200: openapi.Response(
                description="JWT tokens returned",
                examples={
                    "application/json": {
                        "refresh": "refresh_token_here",
                        "access": "access_token_here",
                        "name": "John Doe"
                    }
                }
            ),
            400: openapi.Response(description="Invalid credentials or input")
        }
    )
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            email = serializer.validated_data["email"]
            password = serializer.validated_data["password"]

            user = authenticate(email=email, password=password)
            if not user:
                return Response({"error": "Invalid Credentials"}, status=400)

            refresh = RefreshToken.for_user(user)
            return Response({
                "refresh": str(refresh),
                "access": str(refresh.access_token),
                "name": user.name
            })

        return Response(serializer.errors, status=400)


class DashboardView(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        responses={
            200: openapi.Response(
                description="Authenticated user dashboard data",
                examples={
                    "application/json": {
                        "message": "Welcome, John Doe",
                        "user": {
                            "id": "1",
                            "name": "John Doe",
                            "email": "john@example.com",
                            "mobile": "1234567890"
                        }
                    }
                }
            ),
            401: "Unauthorized"
        }
    )
    def get(self, request):
        user = request.user
        return Response({
            "message": f"Welcome, {user.name}",
            "user": {
                "id": str(user.id),
                "name": user.name,
                "email": user.email,
                "mobile": user.mobile
            }
        })
