
from django import forms
from .models import Review


class ReviewForm(forms.ModelForm):

    class Meta:
        model = Review

        fields = [
            'rating',
            'title',
            'comment',
        ]

        widgets = {
            'rating': forms.Select(
                attrs={'class': 'form-control'}
            ),

            'title': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Give your review a title'
                }
            ),

            'comment': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Share your experience with this product',
                    'rows': 5
                }
            ),
        }
