from cart.models import CartModel, OrderModel, Order_Items
from shop.models import Category
from django.contrib import admin
admin.site.register(CartModel)
admin.site.register(OrderModel)
admin.site.register(Order_Items)