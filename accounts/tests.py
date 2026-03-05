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
        # URL pattern is mounted under 'comptes/' in project urls
        response = self.client.post('/comptes/login/', {'username': 'testuser2', 'password': 'password'})
        self.assertRedirects(response, '/comptes/dashboard/')

    def test_register_view(self):
        response = self.client.post('/comptes/register/', {
            'username': 'newuser',
            'email': 'new@example.com',
            'password': 'newpassword'
        })
        self.assertRedirects(response, '/comptes/dashboard/')
        self.assertTrue(User.objects.filter(username='newuser').exists())