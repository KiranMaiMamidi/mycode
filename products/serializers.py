from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    vendor_name = serializers.CharField(source='vendor.company_name', read_only=True)

    class Meta:
        model = Product
        fields = ['id', 'vendor', 'vendor_name', 'name', 'description', 'price', 'stock', 'category', 'created_at', 'updated_at']
