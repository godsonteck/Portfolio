from django import forms
from .models import Story

class StoryForm(forms.ModelForm):
    class Meta:
        model = Story
        fields = ('content', 'image')
        widgets = {
            'content': forms.Textarea(attrs={
                'rows': 2,
                'placeholder': 'Share your story...',
                'class': 'form-control'
            }),
        }
