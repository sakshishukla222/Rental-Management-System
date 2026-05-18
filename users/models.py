from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = [
        ('owner', 'Owner'),
        ('user', 'User'),
    ]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='user')

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    # WARNING: Storing passwords in plain text is a security risk!
    original_password = models.CharField(max_length=128)