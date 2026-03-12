from rest_framework import generics, permissions, status
from rest_framework.response import Response
from django.contrib.auth import authenticate, get_user_model
from .serializers import RegisterSerializer, LoginSerializer

User = get_user_model()


# -------------------------
# Register
# -------------------------
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    # def create(self, request, *args, **kwargs):
    #     serializer = self.get_serializer(data=request.data)
    #     serializer.is_valid(raise_exception=True)
    #     user = serializer.save()
    #     return Response(
    #         {
    #             "message": "User registered successfully",
    #             "user_id": user.id,
    #             "email": user.email,
    #             "phone": user.phone
    #         },
    #         status=status.HTTP_201_CREATED
    #     )


# -------------------------
# Login
# -------------------------
class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer
    permission_classes = [permissions.AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        identifier = serializer.validated_data["identifier"]
        password = serializer.validated_data["password"]

        # Use your custom backend (email or phone)
        user = authenticate(username=identifier, password=password)

        if user:
            return Response({
                "message": "Login successful",
                "user_id": user.id,
                "email": user.email,
                "phone": user.phone
            }, status=status.HTTP_200_OK)

        return Response(
            {"error": "Invalid credentials"},
            status=status.HTTP_401_UNAUTHORIZED
        )


# -------------------------
# Profile
# -------------------------
class ProfileView(generics.RetrieveAPIView):
    serializer_class = RegisterSerializer  # reuse serializer to show email, phone
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user