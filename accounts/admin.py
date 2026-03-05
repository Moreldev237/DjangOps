from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from django.utils.html import format_html
from django.urls import reverse
from .models import UserProfile

class UserProfileInline(admin.StackedInline):
    """Inline pour le profil utilisateur"""
    model = UserProfile
    can_delete = False
    fieldsets = (
        ('Informations personnelles', {
            'fields': ('bio', 'avatar', 'phone', 'birth_date')
        }),
        ('Professionnel', {
            'fields': ('company', 'job_title', 'years_of_experience')
        }),
        ('Préférences', {
            'fields': ('newsletter_subscription', 'email_notifications')
        }),
    )

class CustomUserAdmin(UserAdmin):
    """Administration personnalisée des utilisateurs"""
    inlines = [UserProfileInline]
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'date_joined', 'user_activity')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'groups', 'date_joined')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('-date_joined',)
    
    def user_activity(self, obj):
        # Compter les inscriptions aux cours
        enrollments = obj.enrollments.count()
        # Compter les tentatives de quiz
        quiz_attempts = obj.quizattempt_set.count()
        # Compter les tickets de support
        support_tickets = obj.support_tickets.count()
        
        return format_html(
            '<span title="Cours: {} | Quiz: {} | Tickets: {}">📚 {} | 📝 {} | 🎫 {}</span>',
            enrollments, quiz_attempts, support_tickets,
            enrollments, quiz_attempts, support_tickets
        )
    user_activity.short_description = 'Activité'
    
    actions = ['send_welcome_email', 'generate_report']
    
    def send_welcome_email(self, request, queryset):
        from django.core.mail import send_mass_mail
        messages = []
        for user in queryset:
            messages.append((
                'Bienvenue sur DjangOps',
                f'Bonjour {user.username},\n\nNous sommes ravis de vous accueillir...',
                'noreply@djangops.com',
                [user.email]
            ))
        send_mass_mail(messages, fail_silently=True)
        self.message_user(request, f"Emails envoyés à {queryset.count()} utilisateurs.")
    send_welcome_email.short_description = "Envoyer un email de bienvenue"
    
    def generate_report(self, request, queryset):
        import csv
        from django.http import HttpResponse
        
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="users_report.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['Username', 'Email', 'Nom', 'Prénom', 'Date inscription', 'Dernière connexion', 'Cours suivis', 'Quiz complétés'])
        
        for user in queryset:
            writer.writerow([
                user.username,
                user.email,
                user.last_name,
                user.first_name,
                user.date_joined.strftime('%Y-%m-%d'),
                user.last_login.strftime('%Y-%m-%d') if user.last_login else '',
                user.enrollments.count(),
                user.quizattempt_set.filter(completed_at__isnull=False).count()
            ])
        
        return response
    generate_report.short_description = "Générer un rapport CSV"

# Réenregistrer le modèle User avec l'admin personnalisée
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    """Gestion des profils utilisateur"""
    list_display = ('user', 'job_title', 'company', 'years_of_experience', 'avatar_preview')
    list_filter = ('years_of_experience', 'newsletter_subscription')
    search_fields = ('user__username', 'user__email', 'company', 'job_title')
    readonly_fields = ('avatar_preview',)
    
    def avatar_preview(self, obj):
        if obj.avatar:
            return format_html('<img src="{}" style="width: 50px; height: 50px; border-radius: 50%; object-fit: cover;" />', obj.avatar.url)
        return format_html('<div style="width: 50px; height: 50px; border-radius: 50%; background: #ccc; display: flex; align-items: center; justify-content: center;">N/A</div>')
    avatar_preview.short_description = 'Aperçu avatar'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user')