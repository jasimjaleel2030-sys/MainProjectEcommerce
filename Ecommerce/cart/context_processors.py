from cart.models import CartModel
def cart_count(request):
    u=request.user
    count=0
    try:
        c=CartModel.objects.filter(user=u)
        for i in c:
            count+=i.quantity
    except:
        pass
    return {'count':count}