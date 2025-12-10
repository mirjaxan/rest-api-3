from django.shortcuts import render, get_object_or_404
from rest_framework.decorators import api_view 
from rest_framework.response import Response 
from rest_framework import status

from .models import Product 
from .serialazer import ProductSerialazer

@api_view()
def all_product_api(request):
	data = Product.objects.all()
	ser  = ProductSerialazer(data,many= True) 

	return Response({"Message": ser.data})


@api_view(['GET'])
def detail_product_api(request, pk):
	product = get_object_or_404(Product, id=pk)
	ser = ProductSerialazer(product)

	return Response(ser.data, status=status.HTTP_202_ACCEPTED)


@api_view(['POST'])
def create_product_api(request):
	ser = ProductSerialazer(data = request.data) 

	if ser.is_valid():
			ser.save()

			return Response(ser.data)

	return Response(ser.errors)



@api_view(['put'])
def update_task_api(request, pk):
	product = get_object_or_404(Product, id=pk)
	ser = ProductSerialazer(data=request.data, instance=product )

	if ser.is_valid():
		name = ser.validated_data.get("name")
		desc = ser.validated_data.get('desc')
		country = ser.validated_data.get('country')

		product.name = name 
		product.desc = desc 
		product.country = country  

		product.save()

		return Response({"Task updated"})

	return ResourceWarning(ser.errors, status=status.HTTP_406_NOT_ACCEPTABLE)


@api_view(['PATCH'])
def update_task_api(request, pk):
	product = get_object_or_404(Product, id = pk) 
	ser = ProductSerialazer(data=request.data, instance=product, partial = True)

	if ser.is_valid():
		name = ser.validated_data.get("name")
		desc = ser.validated_data.get('desc')
		country = ser.validated_data.get('country')

		product.name = name 
		product.desc = desc 
		product.country = country  

		product.save()

		return Response({"Task Updated"})

	return Response({"Message": "Error"}, status=status.HTTP_406_NOT_ACCEPTABLE)


@api_view(['DELETE'])
def delete_product_api(request, pk):
		product = get_object_or_404(Product, id=pk)
		ser = ProductSerialazer(data=request.data, instance=product) 

		product.delete()

		return Response({"Product Deleted"})
		
