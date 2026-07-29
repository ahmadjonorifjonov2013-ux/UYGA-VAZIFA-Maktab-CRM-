from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RegisterView, MeProfileView, ProfileViewSet

router = DefaultRouter()
router.register('profiles', ProfileViewSet, basename='profile')

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('me/', MeProfileView.as_view(), name='me'),
    path('', include(router.urls)),
]