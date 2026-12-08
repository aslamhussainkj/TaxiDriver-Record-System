from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Driver
from django.shortcuts import render, redirect, get_object_or_404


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
        return redirect('driver_list')

    return render(request, 'drivers/add_driver.html')

def driver_list(request):
    drivers = Driver.objects.all()
    return render(request, 'drivers/driver_list.html', {
        'drivers': drivers
    })


def edit_driver(request, id):
    driver = Driver.objects.get(id=id)

    if request.method == 'POST':
        driver.name = request.POST.get('name', '').strip()
        driver.licence_number = request.POST.get('licence_number', '').strip()
        driver.vehicle_number = request.POST.get('vehicle_number', '').strip()
        driver.phone = request.POST.get('phone', '').strip()

        if not all([
            driver.name,
            driver.licence_number,
            driver.vehicle_number,
            driver.phone
        ]):
            messages.error(request, 'Please fill in all the fields.')
            return render(request, 'drivers/edit_driver.html', {
                'driver': driver
            })

        driver.save()

        messages.success(request, 'Driver details updated successfully!')
        return redirect('driver_list')

    return render(request, 'drivers/edit_driver.html', {
        'driver': driver
    })


def delete_driver(request, id):
    driver = get_object_or_404(Driver, id=id)

    if request.method == 'POST':
        driver.delete()
        messages.success(request, 'Driver deleted successfully!')
        return redirect('driver_list')

    return render(request, 'drivers/delete_driver.html', {
        'driver': driver
    })
