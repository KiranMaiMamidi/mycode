from rest_framework import serializers
from .models import User, VendorProfile

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'is_vendor', 'is_customer', 'vip_tier']

class VendorProfileSerializer(serializers.ModelSerializer):
    # user = UserSerializer(read_only=True)
    
    class Meta:
        model = VendorProfile
        fields = ['id', 'user', 'company_name', 'commission_rate', 'created_at']
