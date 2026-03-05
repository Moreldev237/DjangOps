from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm, NewsletterForm
from .models import SiteSettings, Testimonial, FAQ, NewsletterSubscriber, ContactMessage


def home(request):
    """Page d'accueil"""
    
    settings = SiteSettings.objects.first()
    testimonials = Testimonial.objects.filter(is_active=True)[:6]
    faqs = FAQ.objects.filter(is_active=True)

    context = {
        "settings": settings,
        "testimonials": testimonials,
        "faqs": faqs,
    }

    return render(request, "core/home.html", context)


def about(request):
    """Page à propos"""
    settings = SiteSettings.objects.first()
    return render(request, "core/about.html", {"settings": settings})


def subscribe_newsletter(request):
    """Inscription à la newsletter"""

    if request.method == "POST":
        email = request.POST.get("email")

        if email:
            subscriber, created = NewsletterSubscriber.objects.get_or_create(
                email=email
            )

            if created:
                messages.success(request, "Inscription réussie à la newsletter.")
            else:
                messages.info(request, "Vous êtes déjà inscrit.")

        return redirect("home")


def contact(request):
    """Formulaire de contact"""

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message,
        )

        messages.success(request, "Votre message a été envoyé.")
        return redirect("contact")

    settings = SiteSettings.objects.first()

    return render(request, "core/contact.html", {"settings": settings})