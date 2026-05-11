from django.db import models
from users.models import User


class Driver(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    license_number = models.CharField(max_length=50)
    vehicle_model = models.CharField(max_length=100)
    vehicle_plate = models.CharField(max_length=20)

    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Driver: {self.user.username}"