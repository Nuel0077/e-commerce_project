
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST

from store.models import Product
from .models import Review
from .forms import ReviewForm


@login_required
@require_POST
def submit_review(request, product_id):

    product = get_object_or_404(Product, id=product_id)

    existing_review = Review.objects.filter(
        user=request.user,
        product=product
    ).first()

    form = ReviewForm(
        request.POST,
        instance=existing_review
    )

    if form.is_valid():
        review = form.save(commit=False)
        review.user = request.user
        review.product = product
        review.save()

        messages.success(
            request,
            'Your review has been submitted successfully!'
        )

    else:
        messages.error(
            request,
            'Please check your review and try again.'
        )

    return redirect('product_detail', slug=product.slug)
