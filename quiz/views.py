from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone

from .models import Quiz, Question, Choice, QuizAttempt, UserAnswer


def quiz_list(request):
    """Liste des quiz disponibles"""

    quizzes = Quiz.objects.filter(is_active=True)

    return render(request, "quiz/quiz_list.html", {
        "quizzes": quizzes
    })


@login_required
def start_quiz(request, quiz_id):
    """Démarrer un quiz"""

    quiz = get_object_or_404(Quiz, id=quiz_id, is_active=True)

    attempt = QuizAttempt.objects.create(
        user=request.user,
        quiz=quiz
    )

    return redirect("quiz:take_quiz", attempt_id=attempt.id)


@login_required
def take_quiz(request, attempt_id):
    """Passer le quiz"""

    attempt = get_object_or_404(QuizAttempt, id=attempt_id, user=request.user)

    questions = attempt.quiz.questions.all().order_by("order")

    if request.method == "POST":

        score = 0
        total_points = 0

        for question in questions:

            selected_choice_id = request.POST.get(f"question_{question.id}")

            if selected_choice_id:

                choice = Choice.objects.get(id=selected_choice_id)

                UserAnswer.objects.create(
                    attempt=attempt,
                    question=question,
                    choice=choice
                )

                if choice.is_correct:
                    score += question.points

            total_points += question.points

        percentage = int((score / total_points) * 100)

        attempt.score = percentage
        attempt.completed_at = timezone.now()
        attempt.passed = percentage >= attempt.quiz.passing_score
        attempt.save()

        return redirect("quiz:quiz_result", attempt_id=attempt.id)

    return render(request, "quiz/take_quiz.html", {
        "attempt": attempt,
        "questions": questions
    })


@login_required
def quiz_result(request, attempt_id):
    """Résultat du quiz"""

    attempt = get_object_or_404(QuizAttempt, id=attempt_id, user=request.user)

    answers = attempt.answers.select_related("question", "choice")

    return render(request, "quiz/quiz_result.html", {
        "attempt": attempt,
        "answers": answers
    })