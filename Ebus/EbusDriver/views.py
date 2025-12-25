from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .models import *   # adjust import
from .forms import *
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from EbusUser.models import *
from django.views.decorators.http import require_POST

def driverregister(request):
    if request.method == "POST":
        form1 = DriverForm(request.POST)
        form2 = DriverRegdForm(request.POST, request.FILES)

        if form1.is_valid() and form2.is_valid():
            # Save user
            user = form1.save(commit=False)
            user.set_password(form1.cleaned_data['password'])  # ✅ correct
            user.save()

            # Save driver profile
            profile = form2.save(commit=False)
            profile.user = user
            profile.save()

            messages.success(request, "Registration successful. Wait for admin approval.")
            return redirect('driverlogin')

    else:
        form1 = DriverForm()
        form2 = DriverRegdForm()

    return render(
        request,
        'ebusdriver/registration.html',
        {"form1": form1, "form2": form2}
    )


def driverlogin(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            try:
                driver = DriverProfile.objects.get(user=user)

                if driver.is_approved:
                    login(request, user)
                    return redirect('driver_dashboard')
                else:
                    messages.error(
                        request,
                        "Your account is pending for approval by admin."
                    )

            except DriverProfile.DoesNotExist:
                messages.error(request, "You are not registered as a driver.")

        else:
            messages.error(request, "Invalid username or password")

    return render(request, "ebusdriver/driverlogin.html")


@login_required
def driver_dashboard(request):
    driver = get_object_or_404(DriverProfile, user=request.user)

    booking = Booking.objects.filter(
        driver=driver,
        status__in=['PENDING', 'PICKED_UP']
    ).order_by('created_at').first()

    return render(
        request,
        "ebusdriver/driverdashboard.html",
        {'booking': booking}
    )



@login_required
@require_POST
def driver_logout(request):
    logout(request)
    return redirect('driverlogin')


@login_required
def mark_picked_up(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)

    if booking.driver.user != request.user:
        messages.error(request, "Unauthorized action")
        return redirect('driver_dashboard')

    booking.status = 'PICKED_UP'
    booking.save()

    return redirect('driver_dashboard')


@login_required
def mark_delivered(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)

    booking.status = 'DELIVERED'
    booking.driver.is_available = True
    booking.driver.save()
    booking.save()

    return redirect('driver_dashboard')
