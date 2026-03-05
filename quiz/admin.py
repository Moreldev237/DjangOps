from django.contrib import admin
from .models import Quiz, Question, Choice, QuizAttempt, UserAnswer


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 2


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "difficulty",
        "time_limit",
        "passing_score",
        "is_active",
        "created_at"
    )

    list_filter = ("difficulty", "is_active")

    search_fields = ("title",)

    inlines = [QuestionInline]


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):

    list_display = ("quiz", "order", "points")

    list_filter = ("quiz",)

    inlines = [ChoiceInline]


@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):

    list_display = ("text", "question", "is_correct")

    list_filter = ("is_correct",)


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "quiz",
        "score",
        "passed",
        "started_at",
        "completed_at"
    )

    list_filter = ("passed", "quiz")

    search_fields = ("user__username",)


@admin.register(UserAnswer)
class UserAnswerAdmin(admin.ModelAdmin):

    list_display = (
        "attempt",
        "question",
        "choice"
    )