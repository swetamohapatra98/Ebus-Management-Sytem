from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class DriverProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    is_approved = models.BooleanField(default=False)
    
    phone_no=models.PositiveIntegerField()
    address=models.CharField(max_length=100)
    vehicle_type = models.CharField(max_length=50)
    vehicle_number = models.CharField(max_length=20)
    photo=models.ImageField(upload_to='driverimg',blank=True,null=True)
    is_available = models.BooleanField(default=True)


    def __str__(self):
        return self.user.username
