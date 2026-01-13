from rest_framework import generics, permissions
from .serializers import RegisterSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import CustomUser
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from .serializers import CustomUserSerializer

class RegisterView(generics.CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

# --- Logout ---
class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # JWT blacklist ishlatmasak ham, foydalanuvchi chiqadi
        return Response({"message": "Successfully logged out"})

# --- Profile GET ---
class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = CustomUserSerializer(request.user)
        return Response(serializer.data)

# --- Profile Update ---
class ProfileUpdateView(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request):
        serializer = CustomUserSerializer(request.user, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def patch(self, request):
        serializer = CustomUserSerializer(request.user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

# --- Reset Password ---
class ResetPasswordView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request):
        user = request.user
        password = request.data.get("password")
        if not password or len(password) < 8:
            return Response({"error": "Password too short"}, status=400)
        user.set_password(password)
        user.save()
        return Response({"message": "Password updated"})
