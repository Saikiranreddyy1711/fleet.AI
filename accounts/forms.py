from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import get_user_model

User = get_user_model()

class FleetUserCreationForm(forms.ModelForm):
    company_name = forms.CharField(max_length=100, required=True, label="Company Name")
    password = forms.CharField(widget=forms.PasswordInput)
    
    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name', 'company_name')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = self.cleaned_data['email'] # Use email as username
        user.set_password(self.cleaned_data['password'])
        user.organization = self.cleaned_data['company_name']
        user.role = User.Role.FLEET_MANAGER # Default to fleet manager for signups
        if commit:
            user.save()
        return user

class FleetAuthenticationForm(AuthenticationForm):
    username = forms.CharField(label="Email or Username", widget=forms.TextInput(attrs={'autofocus': True}))
