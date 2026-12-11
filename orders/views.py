
from decimal import Decimal

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction

from store.models import Product
from cart.cart import Cart
from .models import Order, OrderItem
from .forms import CheckoutForm


@login_required
def checkout(request):

    cart = Cart(request)
    cart_items = list(cart)

    if not cart_items:
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart_detail')

    if request.method == 'POST':
        form = CheckoutForm(request.POST)

        if form.is_valid():

            try:
                with transaction.atomic():

                    locked_items = []
                    total_amount = Decimal('0.00')

                    for item in cart_items:
                        product = Product.objects.select_for_update().get(
                            id=item['product'].id
                        )

                        quantity = item['quantity']

                        if (
                            not product.is_available
                            or quantity <= 0
                            or product.stock < quantity
                        ):
                            raise ValueError(
                                f'{product.name} is no longer available '
                                'in the requested quantity.'
                            )

                        locked_items.append((product, quantity))

                        total_amount += product.price * quantity

                    order = Order.objects.create(
                        user=request.user,
                        full_name=form.cleaned_data['full_name'],
                        email=form.cleaned_data['email'],
                        phone=form.cleaned_data['phone'],
                        address=form.cleaned_data['address'],
                        city=form.cleaned_data['city'],
                        state=form.cleaned_data['state'],
                        payment_method='cod',
                        total_amount=total_amount,
                    )

                    for product, quantity in locked_items:

                        OrderItem.objects.create(
                            order=order,
                            product=product,
                            product_name=product.name,
                            price=product.price,
                            quantity=quantity,
                        )

                        product.stock -= quantity
                        product.save(update_fields=['stock'])

                    cart.clear()

            except (ValueError, Product.DoesNotExist) as error:
                messages.error(request, str(error))
                return redirect('cart_detail')

            messages.success(
                request,
                'Your order has been placed successfully!'
            )

            return redirect('order_success', order_id=order.id)

    else:
        form = CheckoutForm(initial={
            'full_name': request.user.get_full_name() or request.user.username,
            'email': request.user.email,
        })

    return render(request, 'orders/checkout.html', {
        'form': form,
        'cart': cart,
    })


@login_required
def order_success(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )

    return render(request, 'orders/order_success.html', {
        'order': order,
    })



@login_required
def my_orders(request):

    orders = Order.objects.filter(
        user=request.user
    ).prefetch_related('items')

    return render(request, 'orders/my_orders.html', {
        'orders': orders,
    })