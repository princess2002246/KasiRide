from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    ROLE_CHOICES = (
        ('passenger', 'Passenger'),
        ('driver', 'Driver'),
    )

    phone_number = models.CharField(max_length=15)

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='passenger'
    )

    def __str__(self):
        return self.username