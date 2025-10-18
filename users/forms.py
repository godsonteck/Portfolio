from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'first_name', 'last_name', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ('first_name', 'last_name', 'email', 'bio', 'profile_picture')
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 3}),
        }

class UserSettingsForm(forms.ModelForm):
    email_notifications = forms.BooleanField(required=False, label="Email notifications")
    private_profile = forms.BooleanField(required=False, label="Private profile")

    class Meta:
        model = CustomUser
        fields = ('email', 'first_name', 'last_name', 'bio', 'profile_picture', 'email_notifications', 'private_profile')
