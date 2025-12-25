from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from EbusUser.forms import *
from EbusDriver.forms import *
from EbusUser.models import Profile, Booking
from EbusDriver.models import DriverProfile


# Create your views here.

def logintype(request):
    return render(request,'logintype.html')

def userlogin(request):
    if request.method == "POST":
        username = request.POST.get("uname")
        password = request.POST.get("upass")
        print(username)
        print(password)

        user = authenticate(request, username=username, password=password)
        print(user)
        if user is not None:
            login(request, user)
            messages.success(request, f"👋 Welcome {user.username}!")
            return redirect('userdashboard')
        else:
            messages.error(request, "⚠️ Invalid username or password")

    return render(request, "ebususer/userlogin.html")


def userregister(request):
    if request.method == "POST":
        form1 = Userform(request.POST)           # For User model
        form2 = UserRegisterForm(request.POST)   # For Profile model

        if form1.is_valid() and form2.is_valid():
            # Save user but set password properly
            user = form1.save()
            
            # Save Profile
            profile = form2.save(commit=False)
            profile.user = user
            profile.role = "USER"
            profile.save()

            messages.success(request, "✅ Registration successful! Please login.")
            return redirect('userlogin')

        else:
            # Show form errors
            messages.error(request, "⚠️ Please fix the errors below.")

    else:
        form1 = Userform()
        form2 = UserRegisterForm()

    return render(request, "ebususer/form.html", {
        "form1": form1,
        "form2": form2
    })

@login_required
def userdashboard(request):
    bookings = Booking.objects.filter(
        user=request.user
    ).exclude(status='DELIVERED').order_by('-created_at')

    return render(
        request,
        "ebususer/userdashboard.html",
        {'bookings': bookings}
    )



@login_required
def user_logout(request):
    logout(request)
    return redirect("userlogin")

@login_required
def user_profile(request):
    profile = get_object_or_404(Profile, user=request.user)
    return render(request, "ebususer/profile.html", {
        "profile": profile
    })

@login_required
def userupdate(request):
    user = request.user
    profile = get_object_or_404(Profile, user=user)

    if request.method == "POST":
        form = UserUpdateForm(request.POST, instance=user)
        form1 = UpdateUserProfileform(request.POST, instance=profile)

        if form.is_valid() and form1.is_valid():
            form.save()
            form1.save()
            messages.success(request, "Profile updated successfully")
            return redirect("user_profile")

    else:
        form = UserUpdateForm(instance=user)
        form1 = UpdateUserProfileform(instance=profile)

    return render(request, "ebususer/update.html", {
        "form": form,
        "form1": form1
    })


@login_required
def book_ride(request):
    if request.method == "POST":
        form = RideBookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.status = 'PENDING'

            # Assign available driver
            driver = DriverProfile.objects.filter(is_available=True).first()

            if driver:
                booking.driver = driver
                driver.is_available = False
                driver.save()

                messages.success(
                    request,
                    f"🚍 Ride booked successfully! Driver {driver.user.username} assigned."
                )
            else:
                messages.warning(
                    request,
                    "⚠️ Ride booked but no drivers available right now."
                )

            booking.save()
            return redirect('userdashboard')
    else:
        form = RideBookingForm()

    return render(request, 'ebususer/book_ride.html', {'form': form})

@login_required
def my_rides(request):
    rides = Booking.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'ebususer/my_rides.html', {'rides': rides})
