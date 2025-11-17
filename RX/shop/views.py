from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse
from django.core.paginator import Paginator, EmptyPage, InvalidPage
from shop.models import Category, Product


def allProdCat(request,c_slug=None):
    c_page=None
    products_list=None
    if c_slug !=None:
        c_page = get_object_or_404(Category,slug=c_slug)
        products_list=Product.objects.all().filter(category=c_page, available=True)
    else:
        products_list=Product.objects.all().filter(available=True)
    
    paginator = Paginator(products_list, 6)
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)

    return render(request,'category.html',{'category':c_page,'products':products})


def pro_detail(request,c_slug,product_slug):
    try:
        product=Product.objects.get(category__slug=c_slug,slug=product_slug)
    except Exception as e:
        raise e
    return render(request,'product.html',{'product':product})

