
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from store.models import Product
from .wishlist import Wishlist
from cart.cart import Cart


def wishlist_detail(request):
    wishlist = Wishlist(request)

    return render(
        request,
        'wishlist/wishlist_detail.html',
        {'wishlist': wishlist}
    )


@require_POST
def wishlist_add(request, product_id):
    wishlist = Wishlist(request)

    product = get_object_or_404(
        Product,
        id=product_id,
        is_available=True
    )

    wishlist.add(product)

    return redirect('wishlist_detail')


@require_POST
def wishlist_remove(request, product_id):
    wishlist = Wishlist(request)

    product = get_object_or_404(
        Product,
        id=product_id
    )

    wishlist.remove(product)

    return redirect('wishlist_detail')


@require_POST
def wishlist_move_to_cart(request, product_id):
    wishlist = Wishlist(request)
    cart = Cart(request)

    product = get_object_or_404(
        Product,
        id=product_id,
        is_available=True
    )

    if product.stock > 0:
        cart.add(product)
        wishlist.remove(product)

    return redirect('cart_detail')
