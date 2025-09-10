from rest_framework import serializers
from ..models import OrderItem

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = '__all__'  # Include all model fields
        read_only_fields = ('id', 'created_at', 'updated_at')