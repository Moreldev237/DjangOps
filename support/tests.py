from django.test import TestCase
from django.contrib.auth.models import User
from .models import SupportTicket, TicketResponse, KnowledgeBaseArticle

class SupportModelsTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='john', password='12345')
        self.ticket = SupportTicket.objects.create(
            user=self.user, subject='Test Ticket', message='Ceci est un test', priority='medium'
        )
        self.article = KnowledgeBaseArticle.objects.create(
            title='Article Test', slug='article-test', content='Contenu test', is_published=True
        )

    def test_ticket_creation(self):
        self.assertEqual(self.ticket.user.username, 'john')
        self.assertEqual(self.ticket.subject, 'Test Ticket')

    def test_ticket_response_creation(self):
        response = TicketResponse.objects.create(ticket=self.ticket, user=self.user, message='Réponse test')
        self.assertEqual(response.ticket.id, self.ticket.id)
        self.assertFalse(response.is_staff_response)

    def test_article_views_increment(self):
        views_before = self.article.views
        self.article.views += 1
        self.article.save()
        self.assertEqual(self.article.views, views_before + 1)