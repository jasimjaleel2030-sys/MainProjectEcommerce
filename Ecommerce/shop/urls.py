"""
URL configuration for Ecommerce project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from shop import views
app_name='shop'
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.Categories.as_view(),name='Categories'),
    path('products/<int:i>',views.Productview.as_view(),name='product'),
    path('product_detail/<int:i>',views.ProductDetail.as_view(),name='product_detail'),
    path('signup',views.RegisterView.as_view(),name='signup'),
    path('login',views.LoginView.as_view(),name='login'),
    path('logout',views.LogoutView.as_view(),name='logout'),
    path('add_product',views.AddProductView.as_view(),name='add_product'),
    path('add_category',views.AddCategoryView.as_view(),name='add_category'),
    path('add_stock/<int:i>',views.AddStockView.as_view(),name='add_stock'),
    path('product_search',views.ProductSearchView.as_view(),name='product_search'),
]
