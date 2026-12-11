
from store.models import Product
from .models import Cart as CartModel, CartItem
from django.db import transaction


class Cart:

    def __init__(self, request):
        self.session = request.session
        self.is_authenticated = request.user.is_authenticated

        if self.is_authenticated:
            self.db_cart, created = CartModel.objects.get_or_create(
                user=request.user
            )

            self.cart = None

        else:
            cart = self.session.get('cart')

            if cart is None:
                cart = self.session['cart'] = {}

            self.cart = cart

    def add(self, product, quantity=1):

        if type(quantity) is not int or quantity <= 0:
            return

        if not product.is_available or product.stock <= 0:
            return

        if self.is_authenticated:
            cart_item, created = CartItem.objects.get_or_create(
                cart=self.db_cart,
                product=product,
                defaults={
                    'quantity': min(quantity, product.stock)
                }
            )

            if not created:
                new_quantity = min(
                    cart_item.quantity + quantity,
                    product.stock
                )

                cart_item.quantity = new_quantity
                cart_item.save(update_fields=['quantity'])

        else:
            product_id = str(product.id)

            if product_id not in self.cart:
                self.cart[product_id] = {'quantity': 0}

            new_quantity = min(
                self.cart[product_id]['quantity'] + quantity,
                product.stock
            )

            self.cart[product_id]['quantity'] = new_quantity

            self.save()

    def merge_session_cart(self):

        if not self.is_authenticated:
            return

        session_cart = self.session.get('cart', {})

        if not session_cart:
            return

        with transaction.atomic():

            for product_id, item in session_cart.items():

                try:
                    product = Product.objects.get(
                        id=product_id,
                        is_available=True
                    )
                except (Product.DoesNotExist, ValueError, TypeError):
                    continue

                if product.stock <= 0:
                    continue

                if not isinstance(item, dict):
                    continue

                quantity = item.get('quantity', 0)

                if type(quantity) is not int or quantity <= 0:
                    continue

                cart_item, created = CartItem.objects.get_or_create(
                    cart=self.db_cart,
                    product=product,
                    defaults={
                        'quantity': min(quantity, product.stock)
                    }
                )

                if not created:
                    new_quantity = min(
                        cart_item.quantity + quantity,
                        product.stock
                    )

                    cart_item.quantity = new_quantity
                    cart_item.save(update_fields=['quantity'])

            self.session.pop('cart', None)
            self.session.modified = True

    def update(self, product, quantity):

        if self.is_authenticated:
            cart_item = CartItem.objects.filter(
                cart=self.db_cart,
                product=product
            ).first()

            if cart_item:
                if quantity > 0 and product.is_available:
                    cart_item.quantity = min(
                        quantity,
                        product.stock
                    )

                    if cart_item.quantity > 0:
                        cart_item.save(update_fields=['quantity'])
                    else:
                        cart_item.delete()

                else:
                    cart_item.delete()

        else:
            product_id = str(product.id)

            if product_id in self.cart:
                if quantity > 0 and product.is_available:
                    self.cart[product_id]['quantity'] = min(
                        quantity,
                        product.stock
                    )

                    if self.cart[product_id]['quantity'] <= 0:
                        self.remove(product)

                else:
                    self.remove(product)

                self.save()

    def save(self):

        if not self.is_authenticated:
            self.session['cart'] = self.cart
            self.session.modified = True

    def remove(self, product):

        if self.is_authenticated:
            CartItem.objects.filter(
                cart=self.db_cart,
                product=product
            ).delete()

        else:
            product_id = str(product.id)

            if product_id in self.cart:
                del self.cart[product_id]
                self.save()

    def clear(self):

        if self.is_authenticated:
            self.db_cart.items.all().delete()

        else:
            self.session['cart'] = {}
            self.session.modified = True
            self.cart = {}

    def __iter__(self):

        if self.is_authenticated:
            cart_items = self.db_cart.items.select_related('product')

            for cart_item in cart_items:
                yield {
                    'product': cart_item.product,
                    'quantity': cart_item.quantity,
                    'total_price': (
                        cart_item.product.price * cart_item.quantity
                    )
                }

        else:
            product_ids = self.cart.keys()

            products = Product.objects.filter(
                id__in=product_ids,
                is_available=True
            )

            for product in products:
                item = self.cart[str(product.id)]

                yield {
                    'product': product,
                    'quantity': item['quantity'],
                    'total_price': (
                        product.price * item['quantity']
                    )
                }

    def __len__(self):

        if self.is_authenticated:
            return sum(
                item.quantity
                for item in self.db_cart.items.all()
            )

        return sum(
            item['quantity']
            for item in self.cart.values()
        )

    def get_total_price(self):

        return sum(
            item['product'].price * item['quantity']
            for item in self
        )
