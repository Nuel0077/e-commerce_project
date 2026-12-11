
from store.models import Product
from .models import Wishlist as WishlistModel, WishlistItem


class Wishlist:

    def __init__(self, request):
        self.session = request.session
        self.is_authenticated = request.user.is_authenticated

        if self.is_authenticated:
            self.wishlist, created = WishlistModel.objects.get_or_create(
                user=request.user
            )

            self.items = None

        else:
            items = self.session.get('wishlist')

            if items is None:
                items = self.session['wishlist'] = []

            self.items = items

    def add(self, product):

        if self.is_authenticated:
            WishlistItem.objects.get_or_create(
                wishlist=self.wishlist,
                product=product
            )

        else:
            product_id = str(product.id)

            if product_id not in self.items:
                self.items.append(product_id)
                self.save()

    def remove(self, product):

        if self.is_authenticated:
            WishlistItem.objects.filter(
                wishlist=self.wishlist,
                product=product
            ).delete()

        else:
            product_id = str(product.id)

            if product_id in self.items:
                self.items.remove(product_id)
                self.save()

    def merge_session_wishlist(self):

        if not self.is_authenticated:
            return

        session_items = self.session.get('wishlist', [])

        for product_id in session_items:
            try:
                product = Product.objects.get(id=product_id)
            except (Product.DoesNotExist, ValueError, TypeError):
                continue

            WishlistItem.objects.get_or_create(
                wishlist=self.wishlist,
                product=product
            )

        self.session.pop('wishlist', None)
        self.session.modified = True

    def save(self):

        if not self.is_authenticated:
            self.session['wishlist'] = self.items
            self.session.modified = True

    def __iter__(self):

        if self.is_authenticated:
            items = self.wishlist.items.select_related('product')

            for item in items:
                yield item.product

        else:
            products = Product.objects.filter(
                id__in=self.items
            )

            for product in products:
                yield product

    def __len__(self):

        if self.is_authenticated:
            return self.wishlist.items.count()

        return len(self.items)
