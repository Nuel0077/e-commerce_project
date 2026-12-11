
from django import forms


class CheckoutForm(forms.Form):

    full_name = forms.CharField(
        max_length=150,
        label='Full Name'
    )

    email = forms.EmailField(
        label='Email Address'
    )

    phone = forms.CharField(
        max_length=20,
        label='Phone Number'
    )

    address = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 3,
            'placeholder': 'Enter your full delivery address'
        }),
        label='Delivery Address'
    )

    city = forms.CharField(
        max_length=100,
        label='City'
    )

    state = forms.CharField(
        max_length=100,
        label='State'
    )
