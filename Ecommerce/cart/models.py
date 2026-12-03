from datetime import timezone
from django.utils import timezone
from django.db import models
from django.contrib.auth.models import User
from shop.models import Products
# Create your models here.
class CartModel(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    product=models.ForeignKey(Products,on_delete=models.CASCADE)
    quantity=models.IntegerField(default=1)
    date_added=models.DateTimeField(auto_now_add=True)

    def subtotal(self):
        return self.product.price * self.quantity
    def __str__(self):
        return self.user.username
class OrderModel(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    address=models.TextField()
    phone=models.IntegerField()
    amount=models.IntegerField(null=True)
    payment_method=models.CharField(max_length=70)
    order_id=models.CharField(max_length=70,null=True)
    ordered_date=models.DateTimeField(default=timezone.now())
    is_ordered=models.BooleanField(default=False)
    delivery_status=models.BooleanField(default=False)
    def __str__(self):
        return str(self.order_id)
class Order_Items(models.Model):
    order=models.ForeignKey(OrderModel,on_delete=models.CASCADE,related_name='order_items')
    product=models.ForeignKey(Products,on_delete=models.CASCADE)
    quantity=models.IntegerField()
