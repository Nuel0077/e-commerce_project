
from django.shortcuts import render, redirect
from .forms import RegisterForm, UsernameUpdateForm
from django.contrib.auth.views import LoginView
from django.contrib.auth.decorators import login_required
from .forms import ProfileUpdateForm

from cart.cart import Cart
from wishlist.wishlist import Wishlist


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'

    def form_valid(self, form):
        response = super().form_valid(form)

        cart = Cart(self.request)
        cart.merge_session_cart()

        wishlist = Wishlist(self.request)
        wishlist.merge_session_wishlist()

        return response


@login_required
def profile(request):
    profile = request.user.profile

    if request.method == 'POST':

        if 'update_profile' in request.POST:
            form = ProfileUpdateForm(
                request.POST,
                request.FILES,
                instance=profile
            )

            if form.is_valid():
                form.save()
                return redirect('profile')

            username_form = UsernameUpdateForm(instance=request.user)

        elif 'update_username' in request.POST:
            username_form = UsernameUpdateForm(
                request.POST,
                instance=request.user
            )

            if username_form.is_valid():
                username_form.save()
                return redirect('profile')

            form = ProfileUpdateForm(instance=profile)

        else:
            form = ProfileUpdateForm(instance=profile)
            username_form = UsernameUpdateForm(instance=request.user)

    else:
        form = ProfileUpdateForm(instance=profile)
        username_form = UsernameUpdateForm(instance=request.user)

    return render(request, 'accounts/profile.html', {
        'form': form,
        'username_form': username_form,
    })
