from django import forms
from .models import Page, PagePost

class PageForm(forms.ModelForm):
    class Meta:
        model = Page
        fields = ['name', 'description', 'cover_image', 'profile_image']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

class PagePostForm(forms.ModelForm):
    class Meta:
        model = PagePost
        fields = ['content', 'image']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 3, 'placeholder': 'What\'s on your mind?'}),
        }
