from django import forms
from .models import Registration

class EventRegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ['name', 'college_id', 'college_mail', 'semester', 'department']
        labels = {
            'college_id': 'College ID',
            'college_mail': 'College Mail ID',
        }
