from django import forms
from .models import HealthRecord
import datetime

class HealthForm(forms.ModelForm):
   
    class Meta:
        model = HealthRecord
        fields = ['name', 'dob', 'weight', 'height']

    def clean_dob(self):
        dob = self.cleaned_data['dob']
        if dob > datetime.date.today():
            raise forms.ValidationError("DOB cannot be in the future.")
        return dob

    def clean_weight(self):
        weight = self.cleaned_data['weight']
        if weight <= 0:
            raise forms.ValidationError("Weight must be positive.")
        return weight

    def clean_height(self):
        height = self.cleaned_data['height']
        if height <= 0:
            raise forms.ValidationError("Height must be positive.")
        return height
