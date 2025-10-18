from django import forms
from .models import Group, GroupPost, GroupPostComment

class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = ['name', 'description', 'cover_image', 'is_private']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }

class GroupPostForm(forms.ModelForm):
    class Meta:
        model = GroupPost
        fields = ['content', 'image']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 3, 'placeholder': 'What\'s on your mind?'}),
        }

class GroupPostCommentForm(forms.ModelForm):
    class Meta:
        model = GroupPostComment
        fields = ['content']
        widgets = {
            'content': forms.TextInput(attrs={'placeholder': 'Write a comment...'}),
        }
