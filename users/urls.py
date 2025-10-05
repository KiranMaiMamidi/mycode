from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, VendorProfileViewSet

router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'vendors', VendorProfileViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
