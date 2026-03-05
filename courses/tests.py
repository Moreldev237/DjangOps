from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Category, Course, Module, Enrollment

class CourseModelTests(TestCase):
    def setUp(self):
        # Créer catégorie
        self.category = Category.objects.create(
            name="Python",
            slug="python",
            icon="fab fa-python"
        )
        # Créer cours
        self.course = Course.objects.create(
            title="Python pour débutants",
            slug="python-pour-debutants",
            category=self.category,
            description="Cours complet Python",
            content="Contenu du cours",
            image="courses/python.png",
            modules_count=5
        )
    
    def test_course_creation(self):
        self.assertEqual(self.course.title, "Python pour débutants")
        self.assertEqual(self.course.category.name, "Python")
        self.assertEqual(str(self.course), self.course.title)


class CourseViewsTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username="testuser", password="12345")
        self.category = Category.objects.create(name="Python", slug="python", icon="fab fa-python")
        self.course = Course.objects.create(
            title="Python pour débutants",
            slug="python-pour-debutants",
            category=self.category,
            description="Cours complet Python",
            content="Contenu du cours",
            image="courses/python.png",
            modules_count=5,
            is_published=True
        )

    def test_course_list_view(self):
        url = reverse('courses:course_list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Python pour débutants")

    def test_course_detail_view(self):
        url = reverse('courses:course_detail', kwargs={'slug': self.course.slug})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.course.description)

    def test_enroll_course_view_redirect(self):
        # Sans login, on doit être redirigé
        url = reverse('courses:enroll_course', kwargs={'course_id': self.course.id})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)  # redirection vers login

    def test_user_enrollment(self):
        # login
        self.client.login(username="testuser", password="12345")
        url = reverse('courses:enroll_course', kwargs={'course_id': self.course.id})
        response = self.client.get(url)
        self.assertRedirects(response, reverse('courses:course_detail', kwargs={'slug': self.course.slug}))
        self.assertTrue(Enrollment.objects.filter(user=self.user, course=self.course).exists())