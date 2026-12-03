from django.contrib import admin

# Register your models here.
from django.contrib import admin

from shop.models import Category,Products

# Register your models here.
admin.site.register(Category)
admin.site.register(Products)