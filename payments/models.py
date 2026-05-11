from django.db import models
from rides.models import Ride


class Payment(models.Model):

    PAYMENT_METHODS = (
        ('cash', 'Cash'),
        ('card', 'Card'),
        ('eft', 'EFT'),
    )

    ride = models.OneToOneField(
        Ride,
        on_delete=models.CASCADE
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHODS
    )

    payment_status = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment {self.id}"