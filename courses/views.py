from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from .models import Course, Module, Enrollment, UserProgress

# Lister tous les cours
class CourseListView(ListView):
    model = Course
    template_name = "courses/course_list.html"
    context_object_name = "courses"
    queryset = Course.objects.filter(is_published=True)

# Détail d'un cours et modules
class CourseDetailView(DetailView):
    model = Course
    template_name = "courses/course_detail.html"
    context_object_name = "course"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['modules'] = self.object.modules.all()
        # check if user is enrolled and compute progress
        user = self.request.user
        context['enrolled'] = False
        context['progress'] = 0
        if user.is_authenticated:
            context['enrolled'] = Enrollment.objects.filter(user=user, course=self.object).exists()
            context['progress'] = self.object.get_progress(user)
        return context

# Inscription à un cours
@login_required
def enroll_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    Enrollment.objects.get_or_create(user=request.user, course=course)
    return redirect('courses:course_detail', slug=course.slug)

# Suivi de progression d'un utilisateur
@login_required
def user_progress(request):
    enrollments = Enrollment.objects.filter(user=request.user)
    return render(request, "courses/user_progress.html", {"enrollments": enrollments})