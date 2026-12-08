
from django.db import models


class Driver(models.Model):
    name = models.CharField(max_length=100)
    licence_number = models.CharField(max_length=50)
    vehicle_number = models.CharField(max_length=20)
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Driver"
        verbose_name_plural = "Drivers"
        ordering = ['name']

