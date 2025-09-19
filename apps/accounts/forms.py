# your_app/forms.py
from django import forms
from allauth.account.forms import SignupForm, LoginForm, ResetPasswordForm
from django.contrib.auth.models import User

class CustomSignupForm(SignupForm):
    """Custom signup form with additional fields"""
    first_name = forms.CharField(
        max_length=30, 
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'First name',
            'class': 'input input-bordered w-full'
        })
    )
    last_name = forms.CharField(
        max_length=30, 
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'Last name',
            'class': 'input input-bordered w-full'
        })
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Customize existing fields
        self.fields['email'].widget.attrs.update({
            'class': 'input input-bordered w-full pr-10',
            'placeholder': 'Enter your email'
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'input input-bordered w-full pr-10',
            'placeholder': 'Create a strong password'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'input input-bordered w-full pr-10',
            'placeholder': 'Confirm your password'
        })

    def save(self, request):
        user = super().save(request)
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.save()
        return user

class CustomLoginForm(LoginForm):
    """Custom login form with enhanced styling"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['login'].widget.attrs.update({
            'class': 'input input-bordered w-full pr-10',
            'placeholder': 'Enter your email'
        })
        self.fields['password'].widget.attrs.update({
            'class': 'input input-bordered w-full pr-10',
            'placeholder': 'Enter your password'
        })
        self.fields['remember'].widget.attrs.update({
            'class': 'checkbox checkbox-primary checkbox-sm'
        })

class CustomResetPasswordForm(ResetPasswordForm):
    """Custom password reset form"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['email'].widget.attrs.update({
            'class': 'input input-bordered w-full pr-10',
            'placeholder': 'Enter your registered email'
        })