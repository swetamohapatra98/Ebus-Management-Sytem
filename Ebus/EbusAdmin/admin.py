from django.contrib import admin
from EbusDriver.models import DriverProfile

# Register your models here.
@admin.register(DriverProfile)
class DriverAdminProfile(admin.ModelAdmin):
    list_display = ('user', 'vehicle_type', 'is_approved')
    list_filter = ('is_approved',)
    search_fields = ('user__username', 'vehicle_number')