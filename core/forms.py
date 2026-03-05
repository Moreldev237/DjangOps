from django import forms
from .models import NewsletterSubscriber, ContactMessage


class NewsletterForm(forms.ModelForm):
    """Formulaire d'inscription à la newsletter"""

    class Meta:
        model = NewsletterSubscriber
        fields = ["email"]
        widgets = {
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Votre email"
            })
        }

    def clean_email(self):
        email = self.cleaned_data.get("email")

        if NewsletterSubscriber.objects.filter(email=email, is_active=True).exists():
            raise forms.ValidationError("Cet email est déjà inscrit.")

        return email


class ContactForm(forms.ModelForm):
    """Formulaire de contact"""

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Votre nom"
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Votre email"
            }),
            "subject": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Sujet"
            }),
            "message": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 5,
                "placeholder": "Votre message"
            }),
        }