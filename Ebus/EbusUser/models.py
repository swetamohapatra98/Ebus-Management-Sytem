from django.db import models
from django.contrib.auth.models import User
from EbusDriver.models import DriverProfile
class Profile(models.Model):
    ROLE_CHOICES = (
        ('ADMIN', "Admin"),
        ('DRIVER', 'Driver'),
        ('USER', 'User')
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    phone_no = models.PositiveIntegerField()
    house_no = models.PositiveIntegerField()
    street = models.CharField(max_length=100)
    landmark = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    country = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.user.username} - {self.role}"


class Booking(models.Model):
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('PICKED_UP', 'Picked Up'),
        ('DELIVERED', 'Delivered'),
        ('CANCELLED', 'Cancelled'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    driver = models.ForeignKey(DriverProfile, on_delete=models.SET_NULL, null=True, blank=True)

    customer_name = models.CharField(max_length=100)
    customer_phone = models.CharField(max_length=15)
    pickup_address = models.TextField()
    drop_address = models.TextField()
    payment_mode = models.CharField(max_length=20)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)
