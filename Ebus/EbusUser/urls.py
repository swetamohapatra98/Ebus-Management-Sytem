from django.urls import path
from . import views

urlpatterns = [
    path('', views.logintype, name='logintype'),
    path('login/user/', views.userlogin, name='userlogin'),
    path('user/register/', views.userregister, name='register'),
    path('user/dashboard/', views.userdashboard, name='userdashboard'),
    path('user/profile/', views.user_profile, name='user_profile'),
    path('user/update/', views.userupdate, name='user_update'),
    path('user/ride_booking/', views.book_ride, name='ride_booking'),
    path('user/my_rides/', views.my_rides, name='my_rides'),
    path('logout/', views.user_logout, name='user_logout'),
]
