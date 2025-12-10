from datetime import datetime
from rest_framework import serializers
from rest_framework.validators import ValidationError
from .models import Product

class ProductSerialazer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=200)
    desc = serializers.CharField()
    country = serializers.CharField(max_length=200)
    category = serializers.CharField(max_length=150)
    publish_time = serializers.DateTimeField(read_only=True)

    def validate(self, data):
        name = data.get('name')

        if not name.istitle():
            raise ValidationError("Name must start with a capital letter!")

        if len(name) < 3:
            raise ValidationError("Name must be at least 3 characters long!")

        return data

    def create(self, validated_data):
      return Product.objects.create(**validated_data)
        