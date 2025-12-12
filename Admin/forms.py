from django import forms
from .models import Course, Payment
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User



class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['cid', 'cname', 'cost', 'duration', 'startDate', 'endDate']

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['payment_method', 'card_number', 'cvv', 'card_expiry']
        widgets = {
            'card_expiry': forms.DateInput(attrs={'type': 'date'}),
        }

