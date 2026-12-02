from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import Category, Product

# Create your views here.
def product_list(request, category_slug=None):
    products = Product.objects.filter(is_active=True).select_related("category")
    category = None

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    
    q = request.GET.get("q","").strip()
    if q:
        products = products.filter(
            Q(name__icontains=q) | Q(description__icontains=q)
        )
    page_obj = Paginator (products, 8).get_page(request.GET.get("page"))

    return render(request, "store/product_list.html",{
        "page_obj": page_obj,
        "categories": Category.objects.all(),
        "category": category,
        "q":q,
    })

def product_detail(request,slug):
    product = get_object_or_404(
    Product.objects.select_related("category"), slug=slug, is_active=True
    )
    return render(request, "store/product_detail.html",{"product":product})