from django import forms
from .models import Poll, PollOption

class PollForm(forms.ModelForm):
    options = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 4, 'placeholder': 'Enter options, one per line'}),
        help_text='Enter each poll option on a new line'
    )

    class Meta:
        model = Poll
        fields = ['question', 'expires_at']
        widgets = {
            'question': forms.TextInput(attrs={'class': 'form-control'}),
            'expires_at': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['expires_at'].required = False

    def save(self, commit=True):
        poll = super().save(commit=False)
        if commit:
            poll.save()
            # Create poll options
            options_text = self.cleaned_data['options']
            for option_text in options_text.strip().split('\n'):
                option_text = option_text.strip()
                if option_text:
                    PollOption.objects.create(poll=poll, text=option_text)
        return poll
