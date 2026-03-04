from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import VideoGenerationViewSet

router = DefaultRouter()
router.register(r'videos', VideoGenerationViewSet, basename='video')

urlpatterns = [
    path('', include(router.urls)),
]
