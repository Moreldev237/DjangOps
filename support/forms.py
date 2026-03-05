from django import forms
from .models import SupportTicket, TicketResponse

class SupportTicketForm(forms.ModelForm):
    class Meta:
        model = SupportTicket
        fields = ['subject', 'message', 'priority']
        widgets = {
            'subject': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Sujet du ticket'}),
            'message': forms.Textarea(attrs={'class': 'form-textarea', 'placeholder': 'Décrivez votre problème'}),
            'priority': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'subject': 'Sujet',
            'message': 'Message',
            'priority': 'Priorité',
        }

    def clean_subject(self):
        subject = self.cleaned_data.get('subject')
        if len(subject) < 5:
            raise forms.ValidationError("Le sujet doit contenir au moins 5 caractères.")
        return subject

class TicketResponseForm(forms.ModelForm):
    class Meta:
        model = TicketResponse
        fields = ['message']
        widgets = {
            'message': forms.Textarea(attrs={'class': 'form-textarea', 'placeholder': 'Votre réponse'}),
        }
        labels = {
            'message': 'Message',
        }

    def clean_message(self):
        message = self.cleaned_data.get('message')
        if len(message) < 3:
            raise forms.ValidationError("Le message doit contenir au moins 3 caractères.")
        return message