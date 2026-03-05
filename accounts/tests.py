from django.test import TestCase
from django.contrib.auth.models import User
from .models import UserProfile

class AccountsModelTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password')
        self.profile = UserProfile.objects.get(user=self.user)

    def test_user_profile_created(self):
        self.assertIsInstance(self.profile, UserProfile)
        self.assertEqual(self.profile.user.username, 'testuser')

class AccountsViewTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='testuser2', password='password')

    def test_login_view(self):
        response = self.client.post('/accounts/login/', {'username': 'testuser2', 'password': 'password'})
        self.assertRedirects(response, '/accounts/home/')

    def test_register_view(self):
        response = self.client.post('/accounts/register/', {
            'username': 'newuser',
            'email': 'new@example.com',
            'password': 'newpassword'
        })
        self.assertRedirects(response, '/accounts/home/')
        self.assertTrue(User.objects.filter(username='newuser').exists())