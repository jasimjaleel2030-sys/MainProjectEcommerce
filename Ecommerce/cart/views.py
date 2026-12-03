from django.contrib.auth.context_processors import auth
from django.shortcuts import render,redirect
from django.contrib import messages
import razorpay
from django.utils.decorators import method_decorator
from django.views import View
from shop.models import Products
from cart.models import CartModel, OrderModel, Order_Items
from cart.forms import OrderForm
# Create your views here.
class AddCartView(View):
    def get(self,request,i):
        p=Products.objects.get(id=i)
        u=request.user
        try:
            c=CartModel.objects.get(user=u,product=p)
            c.quantity+=1
            c.save()
        except:
            c=CartModel.objects.create(user=u,product=p)
            c.save()
        return redirect('cart:cart_view')
class CartView(View):
    def get(self,request):
        total=0
        u=request.user
        try:
            c=CartModel.objects.filter(user=u)
            for i in c:
                total+=i.quantity*i.product.price
        except:
            pass
        return render(request,'addtocart.html',{'cart':c,'total':total})
class CartDecrement(View):
    def get(self,request,i):
        u=request.user
        p=Products.objects.get(id=i)
        try:
            c=CartModel.objects.get(user=u,product=p)
            if c.quantity>1:
                c.quantity-=1
                c.save()
            else:
                c.delete()
        except:
            pass
        return redirect('cart:cart_view')
class CartRemove(View):
    def get(self,request,i):
        u=request.user
        p=Products.objects.get(id=i)
        try:
            c=CartModel.objects.get(user=u,product=p)
            c.delete()
        except:
            pass
        return redirect('cart:cart_view')
def check_stock(c):
    stock=True
    for i in c:
        if i.product.stock<i.quantity:
            stock=False
            break
    return stock

class Checkout(View):
    def get(self,request):
        form_instance=OrderForm()
        return render(request,'checkout.html',{'form':form_instance})
    def post(self,request):
        u=request.user
        c=CartModel.objects.filter(user=u)
        stock=check_stock(c)
        if stock:
            form_instance=OrderForm(request.POST)
            if form_instance.is_valid():
                o=form_instance.save(commit=False)
                o.user=u
                o.save()
                total=0
                for i in c:
                    total+=i.quantity*i.product.price
                    order_items=Order_Items.objects.create(order=o,product=i.product,quantity=i.quantity)
                    order_items.save()
                if o.payment_method=='online':
                    client=razorpay.Client(auth=('rzp_test_U3zELhqcY8OTav','fvusI7TbMs9USae7mJv8TwsM'))
                    payment_response=client.order.create(dict(amount=total*100,currency='INR'))
                    print(payment_response)
                    order_id=payment_response['id']
                    o.order_id=order_id
                    o.amount=payment_response['amount']
                    o.save()
                    return render(request,'payment.html',{'payment':payment_response})
                elif o.payment_method=='cod':
                    o.is_ordered = True
                    o.amount = total
                    o.save()
                    items = Order_Items.objects.filter(order=o)
                    for i in items:
                        i.product.stock -= i.quantity
                        i.product.save()
                    c.delete()
                    return redirect('shop:Categories')
                else:
                    pass
        else:
            messages.error(request,'Sorry!,Items currently not available')
            return render(request,'payment.html')

class PaymentView(View):
    def get(self,request):
        return render(request,'payment.html')

from django.contrib.auth import login
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
@method_decorator(csrf_exempt,name='dispatch')
class PaymentSuccess(View):
    def post(self,request,i):
        u=User.objects.get(username=i)
        login(request,u)
        print(request.POST)
        o_id=request.POST['razorpay_order_id']
        o=OrderModel.objects.get(order_id=o_id)
        o.is_ordered = True
        o.save()
        items=Order_Items.objects.filter(order=o)
        for i in items:
            i.product.stock-=i.quantity
            i.product.save()
        c=CartModel.objects.filter(user=request.user)
        c.delete()
        return render(request,'payment_success.html')

class YourOrders(View):
    def get(self,request):
        u=request.user
        o=OrderModel.objects.filter(user=u,is_ordered=True)
        return render(request,'your_orders.html',{'orders':o})


