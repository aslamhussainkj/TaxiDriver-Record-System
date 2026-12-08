
from django.contrib import admin
from .models import Driver


@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'licence_number', 'vehicle_number', 'phone')
    search_fields = ('name', 'licence_number', 'vehicle_number')
