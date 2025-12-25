from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import ListView
from EbusDriver.forms import DriverForm, DriverRegdForm
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from EbusDriver.models import DriverProfile
from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth import authenticate, login



# Create your views here.

def adminlogin(request):
    if request.method == "POST":
        username = request.POST.get("uname")
        password = request.POST.get("upass")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            # ✅ Only allow staff / superuser
            if user.is_staff or user.is_superuser:
                login(request, user)
                return redirect('driver_list')
            else:
                messages.error(request, "You are not authorized as admin.")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "ebusadmin/adminlogin.html")


@login_required
def create_driver(request):
    if not (request.user.is_staff or request.user.is_superuser):
        messages.error(request, "Unauthorized access")
        return redirect('adminlogin')


    if request.method == "POST":
        user_form = DriverForm(request.POST)
        profile_form = DriverRegdForm(request.POST)

        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])
            user.save()

            profile = profile_form.save(commit=False)
            profile.user = user
            profile.is_approved = True
            profile.save()

            messages.success(request, "Driver account created")
            return redirect('driver_list')

class DriverApprovalListView(LoginRequiredMixin,UserPassesTestMixin,ListView):
    model=DriverProfile
    template_name = 'EbusAdmin/admin_driver_list.html'
    context_object_name = 'drivers'

    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser
    

def approve_driver(request, driver_id):
    if request.user.is_staff:
        driver = get_object_or_404(DriverProfile, id=driver_id)
        driver.is_approved = True
        driver.save()
        messages.success(request, "Driver approved successfully")
    return redirect('driver_list')


def reject_driver(request, driver_id):
    if request.user.is_staff:
        driver = get_object_or_404(DriverProfile, id=driver_id)
        driver.delete()
        messages.error(request, "Driver rejected and removed")
    return redirect('driver_list')