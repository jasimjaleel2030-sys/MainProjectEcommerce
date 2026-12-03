from django.contrib.auth import authenticate,login,logout
from django.shortcuts import render,redirect
from django.views import View
from django.contrib import messages

from shop.models import Category,Products
from shop.forms import RegisterForm, LoginForm,ProductForm,CategoryForm,StockForm


# Create your views here.
class Categories(View):
    def get(self,request):
        c=Category.objects.all()
        return render(request,'categories.html',{'categories':c})
class Productview(View):
    def get(self,request,i):
        c=Category.objects.get(id=i)
        return render(request,'products.html',{'category':c})
class ProductDetail(View):
    def get(self,request,i):
        p=Products.objects.get(id=i)
        return render(request,'product_details.html',{'product':p})
class RegisterView(View):
    def get(self,request):
        form_instance=RegisterForm()
        return render(request,'register.html',{'form':form_instance})
    def post(self,request):
        form_instance=RegisterForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:login')
class LoginView(View):
    def get(self,request):
        form_instance=LoginForm()
        return render(request,'login.html',{'form':form_instance})
    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            user=form_instance.cleaned_data['username']
            pwd=form_instance.cleaned_data['password']
            user=authenticate(username=user,password=pwd)
            if user and user.is_superuser==True:
                login(request,user)
                return render(request,'admin_home.html',{'form':form_instance})
            elif user and user.is_superuser!=True:
                login(request,user)
                return redirect('shop:Categories')
            else:
                messages.error(request,'Username or Password is wrong!')
                return redirect('shop:login')
class LogoutView(View):
    def get(self,request):
        logout(request)
        return redirect('shop:Categories')
from django.contrib.auth.mixins import LoginRequiredMixin,UserPassesTestMixin
class AddProductView(LoginRequiredMixin,UserPassesTestMixin,View):
    def test_func(self):
        return self.request.user.is_superuser
    def get(self,request):
        form_instance=ProductForm()
        return render(request,'add_product.html',{'form':form_instance})
    def post(self,request):
        form_instance=ProductForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:Categories')
class AddCategoryView(LoginRequiredMixin,UserPassesTestMixin,View):
    def test_func(self):
        return self.request.user.is_superuser
    def get(self,request):
        form_instance=CategoryForm()
        return render(request,'add_category.html',{'form':form_instance})
    def post(self,request):
        form_instance=CategoryForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:Categories')
class AddStockView(LoginRequiredMixin,UserPassesTestMixin,View):
    def test_func(self):
        return self.request.user.is_superuser
    def get(self,request,i):
        a=Products.objects.get(id=i)
        form_instance=StockForm(instance=a)
        return render(request,'add_stock.html',{'form':form_instance})
    def post(self,request,i):
        a=Products.objects.get(id=i)
        form_instance=StockForm(request.POST,instance=a)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('shop:Categories')
class ProductSearchView(View):
    def get(self,request):
        p=request.GET.get('name')
        o=Products.objects.filter(name__icontains=p)
        return render(request,'search_detail.html',{'product':o})