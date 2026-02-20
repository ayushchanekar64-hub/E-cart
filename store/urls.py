from django.urls import path
from . import views
from . import login_views

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.product_list, name='product_list'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('category/<slug:category_slug>/', views.product_list, name='product_list_by_category'),
    path('categories/', views.category_list, name='category_list'),
    path('signup/', views.signup, name='signup'),
]
