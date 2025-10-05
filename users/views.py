from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import User, VendorProfile
from .serializers import UserSerializer, VendorProfileSerializer
from django.contrib.auth import get_user_model
from rest_framework import permissions
from rest_framework.permissions import AllowAny
User = get_user_model()

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    @action(detail=True, methods=['post'])
    def upgrade_vip(self, request, pk=None):
        user = self.get_object()
        user.vip_tier = True
        user.save()
        return Response({'status': 'VIP upgraded'})



class VendorProfileViewSet(viewsets.ModelViewSet):
    queryset = VendorProfile.objects.all()
    serializer_class = VendorProfileSerializer
    permission_classes = [AllowAny]

    # def perform_create(self, serializer):
    #     serializer.save(user=self.request.user)
