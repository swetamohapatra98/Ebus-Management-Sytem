from django.urls import path
from EbusAdmin import views
from .views import DriverApprovalListView
from django.contrib.auth.views import LogoutView
from django.urls import path

urlpatterns = [
    path('', views.adminlogin, name='adminlogin'),
    path('drivers/', DriverApprovalListView.as_view(), name='driver_list'),
    path('drivers/approve/<int:driver_id>/', views.approve_driver, name='approve_driver'),
    path('drivers/reject/<int:driver_id>/', views.reject_driver, name='reject_driver'),
    path('logout/', LogoutView.as_view(), name='logout'),
]
