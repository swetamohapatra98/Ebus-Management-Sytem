from django.urls import path
from . import views

urlpatterns = [
    path('register/',views.driverregister,name='driverregister'),
    path('login/',views.driverlogin,name='driverlogin'),
    path('dashboard/', views.driver_dashboard, name='driver_dashboard'),
    path('logout/', views.driver_logout, name='driver_logout'),
    path('pickup/<int:booking_id>/', views.mark_picked_up, name='mark_picked_up'),
    path('deliver/<int:booking_id>/', views.mark_delivered, name='mark_delivered'),

]
