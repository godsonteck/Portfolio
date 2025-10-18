from django import forms
from .models import Reel, ReelComment

class ReelForm(forms.ModelForm):
    class Meta:
        model = Reel
        fields = ['video', 'caption']
        widgets = {
            'caption': forms.TextInput(attrs={'placeholder': 'Add a caption...'}),
        }

class ReelCommentForm(forms.ModelForm):
    class Meta:
        model = ReelComment
        fields = ['content']
        widgets = {
            'content': forms.TextInput(attrs={'placeholder': 'Add a comment...'}),
        }
