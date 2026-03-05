from django.test import TestCase
from .models import NewsletterSubscriber, FAQ, Testimonial


class NewsletterSubscriberTest(TestCase):

    def test_create_subscriber(self):
        subscriber = NewsletterSubscriber.objects.create(
            email="test@example.com"
        )

        self.assertEqual(subscriber.email, "test@example.com")
        self.assertTrue(subscriber.is_active)


class FAQTest(TestCase):

    def test_create_faq(self):
        faq = FAQ.objects.create(
            question="What is Django?",
            answer="A Python web framework",
            order=1
        )

        self.assertEqual(str(faq), "What is Django?")


class TestimonialTest(TestCase):

    def test_create_testimonial(self):
        testimonial = Testimonial.objects.create(
            name="John Doe",
            content="Great course!",
            rating=5
        )

        self.assertEqual(testimonial.rating, 5)
        self.assertTrue(testimonial.is_active)


class CoreViewsTest(TestCase):

    def test_about_view(self):
        from django.urls import reverse
        response = self.client.get(reverse('core:about'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "À propos de DjangOps")