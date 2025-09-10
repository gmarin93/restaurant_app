from rest_framework import serializers
from ..models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'  # Include all model fields
        read_only_fields = ('id', 'created_at', 'updated_at')