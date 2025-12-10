from django.shortcuts import render, get_object_or_404
from rest_framework.decorators import  api_view 
from rest_framework.response import Response 
from rest_framework import status 

from .models import CategoryModel 
from .serialazer import CatergortSerialazer 

@api_view()
def home_category_api(request):
	cart = CategoryModel.objects.all()
	ser = CatergortSerialazer(cart, many = True )

	return Response(ser.data)


@api_view()
def detail_category(request, pk):
	cart = get_object_or_404(CategoryModel, id = pk)
	ser = CatergortSerialazer(cart) 

	return Response(ser.data)

@api_view(['POST'])
def create_category_api(request):
		ser = CatergortSerialazer(data = request.data) 

		if ser.is_valid():
				ser.save()
				return Response(ser.data)
		
		return Response(ser.errors)

@api_view(['PUT'])
def update_category_api(request, pk):
	cart = get_object_or_404(CategoryModel, id = pk)
	serialzer = CatergortSerialazer(data = request.data, instance = cart)

	if serialzer.is_valid():
		name = serialzer.validated_data.get('name')
		desc = serialzer.validated_data.get('desc')
		
		cart.name = name
		cart.desc = desc 

		cart.save() 

		return Response(serialzer.data, status=200)
	
	return Response(serialzer.errors)

@api_view(['PATCH'])
def patch_category_api(request, pk):
	cart = get_object_or_404(CategoryModel, id = pk)
	serialzer = CatergortSerialazer(data = request.data, instance = cart, partial = True)

	if serialzer.is_valid():
		name = serialzer.validated_data.get('name')
		desc = serialzer.validated_data.get('desc')
		
		cart.name = name
		cart.desc = desc 

		cart.save() 

		return Response({"Message": "Category Updated"})
	
	return Response(serialzer.errors, status)


@api_view(['DELETE'])
def delete_api_view(request, pk):
	cart  = get_object_or_404(CategoryModel, pk = pk)
	cart.delete()
	return Response({"Message": "Cart deleted"})