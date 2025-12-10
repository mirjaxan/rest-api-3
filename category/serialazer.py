from rest_framework import serializers 
from rest_framework.validators import ValidationError

from .models import CategoryModel

class CatergortSerialazer(serializers.Serializer):
	id = serializers.IntegerField(read_only = True)
	name = serializers.CharField(max_length = 200)
	desc = serializers.CharField()
	published_time = serializers.DateTimeField(read_only=True)

	def validate(self, data):
		name = data.get('name')

		if not name.istitle():
			raise ValidationError("Name must be Title!")
		
		return data

	def create(self, validated_data):
		return CategoryModel.objects.create(**validated_data)