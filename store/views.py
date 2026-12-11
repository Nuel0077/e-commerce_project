from django.shortcuts import render, get_object_or_404
from .models import Category, Product
from reviews.models import Review

# Create your views here.

def home(request):
    categories = Category.objects.filter(is_active=True)

    products = Product.objects.filter(is_available=True)

    featured_products = products.filter(is_featured=True)

    context = {
        'categories': categories,
        'products': products,
        'featured_products': featured_products,
    }

    return render(request, 'store/home.html', context)



def product_detail(request, slug):
    product = get_object_or_404(
        Product,
        slug=slug,
        is_available=True
    )

    reviews = product.reviews.select_related('user').all()

    user_review = None

    if request.user.is_authenticated:
        user_review = Review.objects.filter(
            product=product,
            user=request.user
        ).first()

    context = {
        'product': product,
        'reviews': reviews,
        'user_review': user_review,
    }

    return render(request, 'store/product_detail.html', context)



def category_detail(request, slug):
    category = get_object_or_404(
        Category,
        slug=slug,
        is_active=True
    )

    products = Product.objects.filter(
        category=category,
        is_available=True
    )

    context = {
        'category': category,
        'products': products,
    }

    return render(request, 'store/category_detail.html', context)