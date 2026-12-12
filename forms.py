from django import forms
from django.utils import timezone
from .models import RentalBooking

class RentalBookingForm(forms.ModelForm):
    class Meta:
        model = RentalBooking
        fields = [
            'renter_name',
            'phone_whatsapp',
            'email',
            'pickup_date',
            'return_date',
            'project_notes',
        ]
        widgets = {
            'renter_name': forms.TextInput(attrs={'placeholder': 'Your full name', 'class': 'form-input'}),
            'phone_whatsapp': forms.TextInput(attrs={'placeholder': '+251 9XX XXX XXX', 'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'placeholder': 'you@example.com', 'class': 'form-input'}),
            'pickup_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-input', 'id': 'pickup_date'}),
            'return_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-input', 'id': 'return_date'}),
            'project_notes': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Shoot details or extra accessory requests...', 'class': 'form-input'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        pickup = cleaned_data.get('pickup_date')
        dropoff = cleaned_data.get('return_date')

        if pickup and pickup < timezone.localdate():
            raise forms.ValidationError("Pickup date cannot be in the past.")
        if pickup and dropoff and dropoff < pickup:
            raise forms.ValidationError("Return date must be on or after the pickup date.")
        return cleaned_data