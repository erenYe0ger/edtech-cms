from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    email = models.EmailField()
    is_admin = models.BooleanField(default=False)
    phone = models.CharField(max_length=15, blank=True)
    avatar = models.ImageField(upload_to="users/avatars/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username