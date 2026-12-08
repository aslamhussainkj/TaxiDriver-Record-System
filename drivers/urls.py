from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('drivers/add/', views.add_driver, name='add_driver'),
]