from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.urls import reverse

PRIORITY_CHOICES = [
    ('low', 'Basse'),
    ('medium', 'Moyenne'),
    ('high', 'Haute'),
    ('urgent', 'Urgente'),
]

STATUS_CHOICES = [
    ('open', 'Ouvert'),
    ('in_progress', 'En cours'),
    ('resolved', 'Résolu'),
    ('closed', 'Fermé'),
]

class SupportTicket(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='support_tickets')
    subject = models.CharField(max_length=255)
    message = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='low')
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='open')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.subject} ({self.user.username})"

    def get_absolute_url(self):
        return reverse('support:ticket_detail', args=[str(self.id)])

class TicketResponse(models.Model):
    ticket = models.ForeignKey(SupportTicket, on_delete=models.CASCADE, related_name='responses')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ticket_responses')
    message = models.TextField()
    is_staff_response = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"Réponse de {self.user.username} sur {self.ticket.subject}"

class KnowledgeBaseArticle(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    content = models.TextField()
    views = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('support:article_detail', args=[self.slug])