from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail

from .models import NewsletterSubscriber


@receiver(post_save, sender=NewsletterSubscriber)
def send_welcome_email(sender, instance, created, **kwargs):
    """Envoie un email lorsqu'un nouvel utilisateur s'inscrit"""

    if created and instance.is_active:

        subject = "Bienvenue à notre Newsletter"
        message = (
            "Merci pour votre inscription à notre newsletter.\n"
            "Vous recevrez bientôt nos dernières actualités."
        )

        send_mail(
            subject,
            message,
            "noreply@djangops.com",
            [instance.email],
            fail_silently=True,
        )