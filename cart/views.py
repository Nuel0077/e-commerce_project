
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from store.models import Product
from .cart import Cart


def cart_detail(request):
    cart = Cart(request)

    context = {
        'cart': cart,
    }

    return render(request, 'cart/cart_detail.html', context)


@require_POST
def cart_add(request, product_id):
    cart = Cart(request)

    product = get_object_or_404(
        Product,
        id=product_id,
        is_available=True
    )

    if product.stock > 0:
        cart.add(product)

    return redirect('cart_detail')


@require_POST
def cart_remove(request, product_id):
    cart = Cart(request)

    product = get_object_or_404(
        Product,
        id=product_id
    )

    cart.remove(product)

    return redirect('cart_detail')


@require_POST
def cart_clear(request):
    cart = Cart(request)
    cart.clear()

    return redirect('cart_detail')


@require_POST
def cart_update(request, product_id):
    cart = Cart(request)

    product = get_object_or_404(
        Product,
        id=product_id
    )

    try:
        quantity = int(request.POST.get('quantity', 1))
    except (ValueError, TypeError):
        return redirect('cart_detail')

    if product.is_available and 1 <= quantity <= product.stock:
        cart.update(product, quantity)

    elif not product.is_available or product.stock <= 0:
        cart.remove(product)

    return redirect('cart_detail')
