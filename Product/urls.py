from django.urls import path 
from .views import all_product_api, detail_product_api, create_product_api, update_task_api, delete_product_api
urlpatterns = [
	path("", all_product_api),
	path("pr/<int:pk>", detail_product_api),
	path("create/", create_product_api), 
	path("update/<int:pk>/", update_task_api),
	path("delete/<int:pk>/", delete_product_api),
]