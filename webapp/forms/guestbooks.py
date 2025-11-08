from django import forms
from webapp.models import Guestbook

class GuestbookForm(forms.ModelForm):
    class Meta:
        model = Guestbook
        fields = ['author_name', 'author_email', 'text']
        widgets = {
            'author_name': forms.TextInput(attrs={'class': 'form-control'}),
            'author_email': forms.EmailInput(attrs={'class': 'form-control'}),
            'text': forms.Textarea(attrs={'class': 'form-control'}),
        }

