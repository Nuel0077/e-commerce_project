
from django.db import models
from django.conf import settings
from cloudinary.models import CloudinaryField


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    profile_picture = CloudinaryField('image', blank=True, null=True)

    phone_number = models.CharField(max_length=20, blank=True)

    address = models.TextField(blank=True)

    bio = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    @property
    def customer_id(self):
        return f"NXR-{self.user_id:06d}"

    def __str__(self):
        return f"{self.user.username}'s Profile"
