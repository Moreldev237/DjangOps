from django.urls import path
from . import views

app_name = "quiz"

urlpatterns = [

    path("", views.quiz_list, name="quiz_list"),

    path("<int:quiz_id>/start/",
         views.start_quiz,
         name="start_quiz"),

    path("attempt/<int:attempt_id>/",
         views.take_quiz,
         name="take_quiz"),

    path("attempt/<int:attempt_id>/result/",
         views.quiz_result,
         name="quiz_result"),

]