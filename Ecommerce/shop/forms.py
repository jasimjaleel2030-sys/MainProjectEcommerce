from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from django.forms.widgets import PasswordInput
from shop.models import Category,Products

class RegisterForm(UserCreationForm):
    class Meta:
        model=User
        fields=('username','password1','password2')
class LoginForm(forms.Form):
    username=forms.CharField()
    password=forms.CharField(widget=PasswordInput)
class CategoryForm(forms.ModelForm):
    class Meta:
        model=Category
        fields='__all__'
class ProductForm(forms.ModelForm):
    class Meta:
        model=Products
        fields=('name','description','price','image','stock','category')
class StockForm(forms.ModelForm):
    class Meta:
        model=Products
        fields=['stock']