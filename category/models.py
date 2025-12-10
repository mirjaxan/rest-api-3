from django.db import models

class CategoryModel(models.Model):
	name  =  models.CharField(max_length=200)
	desc  = models.TextField()
	published_time = models.DateTimeField(auto_now_add=True)