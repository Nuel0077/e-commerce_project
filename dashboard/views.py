from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import get_user_model
from django.db.models import Sum

from store.models import Product, Category
from orders.models import Order


User = get_user_model()


@staff_member_required
def admin_dashboard(request):
    context = {
        'total_products': Product.objects.count(),
        'total_categories': Category.objects.count(),
        'total_customers': User.objects.filter(is_staff=False, is_superuser=False).count(),
        'total_orders': Order.objects.count(),

        'total_revenue': Order.objects.filter(
            payment_status='paid'
        ).aggregate(total=Sum('total_amount'))['total'] or 0,

        'recent_orders': Order.objects.order_by('-created_at')[:5],
    }

    return render(request, 'dashboard/admin_dashboard.html', context)