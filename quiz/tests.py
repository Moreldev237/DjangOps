from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from .models import Quiz, Question, Choice, QuizAttempt, UserAnswer
from courses.models import Course, Module


class QuizModelTest(TestCase):

    def setUp(self):
        self.quiz = Quiz.objects.create(
            title="Python Basics",
            difficulty="beginner",
            time_limit=10,
            passing_score=70
        )

    def test_quiz_creation(self):
        """Test création quiz"""
        self.assertEqual(self.quiz.title, "Python Basics")
        self.assertTrue(self.quiz.is_active)

    def test_quiz_str(self):
        """Test méthode __str__"""
        self.assertEqual(str(self.quiz), "Python Basics")


class QuestionChoiceTest(TestCase):

    def setUp(self):
        self.quiz = Quiz.objects.create(title="Django Quiz")

        self.question = Question.objects.create(
            quiz=self.quiz,
            text="What is Django?",
            order=1
        )

        self.choice1 = Choice.objects.create(
            question=self.question,
            text="A Python framework",
            is_correct=True
        )

        self.choice2 = Choice.objects.create(
            question=self.question,
            text="A JavaScript library",
            is_correct=False
        )

    def test_question_creation(self):
        self.assertEqual(self.question.quiz, self.quiz)

    def test_choice_correct(self):
        self.assertTrue(self.choice1.is_correct)
        self.assertFalse(self.choice2.is_correct)


class QuizAttemptTest(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="testuser",
            password="password123"
        )

        self.quiz = Quiz.objects.create(title="Test Quiz")

        self.attempt = QuizAttempt.objects.create(
            user=self.user,
            quiz=self.quiz
        )

    def test_attempt_creation(self):
        """Test tentative quiz"""
        self.assertEqual(self.attempt.user.username, "testuser")
        self.assertEqual(self.attempt.quiz.title, "Test Quiz")
        self.assertEqual(self.attempt.score, 0)

    def test_attempt_str(self):
        """Test __str__"""
        expected = f"{self.user.username} - {self.quiz.title} - {self.attempt.score}%"
        self.assertEqual(str(self.attempt), expected)


class QuizViewsTest(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="student",
            password="testpass123"
        )

        self.quiz = Quiz.objects.create(
            title="Python Test",
            is_active=True
        )

    def test_quiz_list_view(self):

        response = self.client.get(reverse("quiz:quiz_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Python Test")

    def test_start_quiz_requires_login(self):

        response = self.client.get(
            reverse("quiz:start_quiz", args=[self.quiz.id])
        )

        self.assertEqual(response.status_code, 302)  # redirect login

    def test_start_quiz_logged_in(self):

        self.client.login(username="student", password="testpass123")

        response = self.client.get(
            reverse("quiz:start_quiz", args=[self.quiz.id])
        )

        self.assertEqual(response.status_code, 302)

        self.assertEqual(QuizAttempt.objects.count(), 1)