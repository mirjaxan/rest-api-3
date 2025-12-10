from django.db import models


class Product(models.Model):
	name = models.CharField(max_length=200)
	desc = models.TextField()
	country = models.CharField(max_length=200)
	category = models.CharField(max_length=200)
	publish_time = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.name
	