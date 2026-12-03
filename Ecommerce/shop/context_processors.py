from shop.models import Category
def menu_links(request):
    m=Category.objects.all()
    return {'links':m}
