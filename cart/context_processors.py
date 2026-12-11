from .cart import Cart
from wishlist.wishlist import Wishlist


def cart_counter(request):
    cart = Cart(request)
    wishlist = Wishlist(request)

    return {
        'cart_quantity': len(cart),
        'wishlist_quantity': len(wishlist),
    }