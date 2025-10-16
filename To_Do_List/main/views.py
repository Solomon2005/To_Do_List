from django.shortcuts import render, get_object_or_404
from .models import Category, Product

def product_list(request, category_slug=None):
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)

    category = None
    if category_slug: # при запросе пользователя категории
        category = get_object_or_404(Category, slug=category_slug)# выдаём категорию которую запросил пользователь через get_object_or_404
        products = products.filter(category=category) # фильтруем все продукты через выбранную категорию

    return render(request, 'main/product/list.html', {
        'category': category,
        'categories': categories,
        'products': products,
    })
