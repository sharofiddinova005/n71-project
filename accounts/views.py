from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from drf_yasg.utils import swagger_auto_schema
from .models import CustomUser
from .serializers import RegisterSerializer, CustomUserSerializer

# --- Register ---
class RegisterView(generics.CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    @swagger_auto_schema(tags=['accounts'], operation_description="Yangi foydalanuvchi ro‘yxatdan o‘tadi")
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)

# --- Logout (Sizda yetishmayotgan qism) ---
class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(tags=['accounts'], operation_description="Tizimdan chiqish")
    def post(self, request):
        return Response({"message": "Successfully logged out"}, status=status.HTTP_200_OK)

# --- Profile GET ---
class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(tags=['accounts'], operation_description="Profil ma'lumotlarini ko'rish")
    def get(self, request):
        serializer = CustomUserSerializer(request.user)
        return Response(serializer.data)

# --- Profile Update ---
class ProfileUpdateView(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(tags=['accounts'], operation_description="Profilni tahrirlash (patch/put)")
    def patch(self, request):
        serializer = CustomUserSerializer(request.user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(tags=['accounts'], operation_description="Profilni to'liq yangilash")
    def put(self, request):
        serializer = CustomUserSerializer(request.user, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# --- Reset Password ---
class ResetPasswordView(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(tags=['accounts'], operation_description="Parolni yangilash")
    def patch(self, request):
        user = request.user
        password = request.data.get("password")
        if not password or len(password) < 8:
            return Response({"error": "Password too short"}, status=status.HTTP_400_BAD_REQUEST)
        user.set_password(password)
        user.save()
        return Response({"message": "Password updated"})