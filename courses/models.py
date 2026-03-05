
from django.db import models
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField
from django.utils import timezone

class Category(models.Model):
    """Catégories de formations"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=50, help_text="Classe Font Awesome (ex: fab fa-python)")
    description = models.TextField(blank=True)
    color = models.CharField(max_length=20, default="blue-600")
    order = models.IntegerField(default=0)
    
    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['order']
    
    def __str__(self):
        return self.name

class Course(models.Model):
    """Formations"""
    LEVEL_CHOICES = [
        ('beginner', 'Débutant'),
        ('intermediate', 'Intermédiaire'),
        ('advanced', 'Avancé'),
    ]
    
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='courses')
    description = models.TextField()
    content = RichTextField()
    image = models.ImageField(upload_to='courses/')
    icon = models.CharField(max_length=50, default="fab fa-python")
    color = models.CharField(max_length=20, default="blue-600")
    
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='beginner')
    duration = models.IntegerField(null=True, blank=True)
    modules_count = models.IntegerField(default=0)
    
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    is_premium = models.BooleanField(default=False)
    is_published = models.BooleanField(default=False)
    
    students_count = models.IntegerField(default=0)
    rating = models.FloatField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    def get_progress(self, user):
        """Calcule la progression d'un utilisateur"""
        if not user.is_authenticated:
            return 0
        completed = UserProgress.objects.filter(
            user=user,
            module__course=self,
            completed=True
        ).count()
        total = self.modules_count
        return int((completed / total) * 100) if total > 0 else 0

class Module(models.Model):
    """Modules de formation"""
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='modules')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    content = RichTextField()
    video_url = models.URLField(blank=True)
    order = models.IntegerField(default=0)
    duration = models.IntegerField(help_text="Durée en minutes", default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"{self.course.title} - {self.title}"

class UserProgress(models.Model):
    """Progression des utilisateurs"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    module = models.ForeignKey(Module, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    last_accessed = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['user', 'module']
    
    def __str__(self):
        return f"{self.user.username} - {self.module.title}"

class Enrollment(models.Model):
    """Inscriptions aux formations"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    enrolled_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    
    class Meta:
        unique_together = ['user', 'course']
    
    def __str__(self):
        return f"{self.user.username} - {self.course.title}"