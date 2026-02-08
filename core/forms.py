from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Movie, Theater, Screen, Show, ComingSoon, Booking

class RegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'role', 'phone_number']

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = '__all__'
        widgets = {
            'release_date': forms.DateInput(attrs={'type': 'date'}),
        }

class TheaterForm(forms.ModelForm):
    class Meta:
        model = Theater
        fields = ['name', 'city', 'address']
        # Owner is usually set automatically in the view

class ScreenForm(forms.ModelForm):
    class Meta:
        model = Screen
        fields = ['theater', 'name', 'total_seats']

class ShowForm(forms.ModelForm):
    class Meta:
        model = Show
        fields = ['movie', 'screen', 'show_time', 'price']
        widgets = {
            'show_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

class ComingSoonForm(forms.ModelForm):
    class Meta:
        model = ComingSoon
        fields = '__all__'

class AdminBookingForm(forms.Form):
    show = forms.ModelChoiceField(queryset=Show.objects.all(), label="Select Show")
    seats = forms.CharField(label="Seat Numbers (e.g., A1, A2)", widget=forms.TextInput(attrs={'placeholder': 'A1, B2'}))
    customer_email = forms.EmailField(required=False, label="Customer Email (Optional, default: You)")

