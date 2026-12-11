
from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver

from orders.models import Order
from .models import Notification


# Remember the previous order status before it is saved
@receiver(pre_save, sender=Order)
def track_order_status(sender, instance, **kwargs):

    if instance.pk:
        try:
            previous_order = Order.objects.get(pk=instance.pk)
            instance._previous_status = previous_order.status

        except Order.DoesNotExist:
            instance._previous_status = None

    else:
        instance._previous_status = None


# Create notifications when an order is placed or its status changes
@receiver(post_save, sender=Order)
def create_order_notification(sender, instance, created, **kwargs):

    if created:

        Notification.objects.create(
            user=instance.user,
            order=instance,
            notification_type='order_placed',
            title='Order Placed Successfully!',
            message=f'Your order #{instance.id} has been received successfully.'
        )

        return

    previous_status = getattr(
        instance,
        '_previous_status',
        None
    )

    if previous_status == instance.status:
        return

    notification_messages = {
        'processing': (
            'order_processing',
            'Your order is being processed.',
            'Your order is now being prepared.'
        ),

        'shipped': (
            'order_shipped',
            'Your order has been shipped!',
            'Your order is on its way.'
        ),

        'delivered': (
            'order_delivered',
            'Your order has been delivered!',
            'Your order has been successfully delivered.'
        ),

        'cancelled': (
            'order_cancelled',
            'Your order has been cancelled.',
            'Your order has been cancelled.'
        ),
    }

    notification_data = notification_messages.get(instance.status)

    if notification_data:

        notification_type, title, message = notification_data

        Notification.objects.create(
            user=instance.user,
            order=instance,
            notification_type=notification_type,
            title=title,
            message=f'Order #{instance.id}: {message}'
        )
