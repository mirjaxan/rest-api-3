from django.urls import path 

from .views import home_category_api, detail_category, create_category_api, update_category_api, patch_category_api, delete_api_view

urlpatterns = [
	path("", home_category_api), 
	path('crt/<int:pk>/', detail_category),
	path('create/', create_category_api),
	path('upt/', update_category_api),
	path('upt/<int:pk>/', patch_category_api),
	path('del/<int:pk>/', delete_api_view),
]