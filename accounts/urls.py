from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import (
    RegisterView, LogoutView, ProfileView,
    ProfileUpdateView, ResetPasswordView
)

urlpatterns = [
    path('', RegisterView.as_view(), name='register'),
    path('', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('', LogoutView.as_view(), name='logout'),
    path('', ProfileView.as_view(), name='profile'),
    path('', ProfileUpdateView.as_view(), name='profile-update'),
    path('', ResetPasswordView.as_view(), name='reset-pass'),
    path('', TokenRefreshView.as_view(), name='token_refresh'),
]




