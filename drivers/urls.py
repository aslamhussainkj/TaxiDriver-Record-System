
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('drivers/', views.driver_list, name='driver_list'),
    path('drivers/add/', views.add_driver, name='add_driver'),
    path('drivers/edit/<int:id>/', views.edit_driver, name='edit_driver'),
    path('drivers/delete/<int:id>/', views.delete_driver, name='delete_driver'),

]
