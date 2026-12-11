
from django.contrib import admin
from django.utils.html import format_html
from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):

    list_display = (
        'profile_picture_preview',
        'user',
        'customer_id',
        'user_email',
        'phone_number',
        'created_at',
    )

    search_fields = (
        'user__username',
        'user__email',
        'phone_number',
    )

    list_filter = ('created_at',)

    readonly_fields = (
        'customer_id',
        'profile_picture_preview',
        'created_at',
        'updated_at',
    )

    @admin.display(description='Profile Picture')
    def profile_picture_preview(self, obj):

        if obj.profile_picture:
            return format_html(
                '<img src="{}" width="45" height="45" '
                'style="border-radius:50%; object-fit:cover;" />',
                obj.profile_picture.url
            )

        return 'No Picture'

    @admin.display(description='Customer ID')
    def customer_id(self, obj):
        return obj.customer_id

    @admin.display(description='Email')
    def user_email(self, obj):
        return obj.user.email
