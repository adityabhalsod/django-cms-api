from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import ContactSubmissionViewSet

router = DefaultRouter()
router.register(r'contact', ContactSubmissionViewSet, basename='contact')

urlpatterns = [
    path('', include(router.urls)),
]
