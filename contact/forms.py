from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = [
            'name', 'email', 'company', 'phone', 
            'project_budget', 'service_interested', 
            'project_description', 'timeline', 'file_attachment'
        ]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Your Full Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'name@company.com'}),
            'company': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Company / Organization'}),
            'phone': forms.TextInput(attrs={'class': 'form-input', 'placeholder': '+1 (555) 000-0000'}),
            'project_budget': forms.Select(attrs={'class': 'form-select'}),
            'service_interested': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Web Dev, AI Integration, LMS'}),
            'project_description': forms.Textarea(attrs={'class': 'form-textarea', 'rows': 4, 'placeholder': 'Tell us about your project goals, scope, and target features...'}),
            'timeline': forms.Select(attrs={'class': 'form-select'}),
            'file_attachment': forms.FileInput(attrs={'class': 'form-file'}),
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email or '@' not in email:
            raise forms.ValidationError("Please provide a valid email address.")
        return email
