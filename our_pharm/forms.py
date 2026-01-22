from django import forms
from .models import *
from django.contrib.auth.models import User

class MedicineForm(forms.ModelForm):
    list_display = ('name', 'category', 'stock','price', 'quantity', 'expiry_date', 'created_at', 'updated_at')
    search_fields = ('name')
    list_filter = ('category', 'expiry_date')


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ["name", "age", "address", "phone", "email"]





class PharmacistForm(forms.ModelForm):
    class Meta:
        model = Pharmacist
        fields = ['full_name', 'license_number', 'email', 'phone']
        labels = {
            'full_name': 'Full Name',
            'licenase_number': 'License Number',
            'email': 'Email',
            'phone': 'Phone Number',
           
        }
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control'}),
            'license_number': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
         
        }

   
class PatientDrugForm(forms.ModelForm):
    class Meta:
        model = PatientDrug
        fields = [
            'patient', 'medicine', 'frequency', 
            'start_date', 'end_date',  
            'status'
        ]
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }

class RegisterForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','password','email']