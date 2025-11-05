from django import forms
from .models import School_data

class school_form(forms.ModelForm):
    class Meta:
        model = School_data
        fields ='__all__'