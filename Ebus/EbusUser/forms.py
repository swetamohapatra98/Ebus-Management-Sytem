from django import forms
from django.contrib.auth import get_user_model
from EbusUser.models import Profile,Booking

User = get_user_model()

class Userform(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user

class UserRegisterForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = "__all__"
        exclude = ['user', 'role']

class UserUpdateForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput,
        required=False,
        help_text="Leave blank to keep current password"
    )

    class Meta:
        model = User
        fields = ["username", "email"]


class UpdateUserProfileform(forms.ModelForm):
    class Meta:
        model=Profile
        fields = "__all__"
        exclude = ['user', 'role']


class RideBookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
            'customer_name',
            'customer_phone',
            'pickup_address',
            'drop_address',
            'payment_mode'
        ]