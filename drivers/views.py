from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Driver


def home(request):
    return render(request, 'drivers/home.html')


def add_driver(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        licence_number = request.POST.get('licence_number', '').strip()
        vehicle_number = request.POST.get('vehicle_number', '').strip()
        phone = request.POST.get('phone', '').strip()

        if not all([name, licence_number, vehicle_number, phone]):
            messages.error(request, 'Please fill in all the fields.')
            return render(request, 'drivers/add_driver.html')

        Driver.objects.create(
            name=name,
            licence_number=licence_number,
            vehicle_number=vehicle_number,
            phone=phone
        )

        messages.success(request, 'Driver added successfully!')
        return redirect('home')

    return render(request, 'drivers/add_driver.html')