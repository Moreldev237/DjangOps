from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from .models import SupportTicket, TicketResponse, KnowledgeBaseArticle

class TicketResponseInline(admin.TabularInline):
    """Inline pour les réponses aux tickets"""
    model = TicketResponse
    extra = 0
    fields = ('user', 'message', 'is_staff_response', 'created_at')
    readonly_fields = ('created_at',)
    
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "user" and hasattr(request, 'user'):
            kwargs['initial'] = request.user.id
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

@admin.register(SupportTicket)
class SupportTicketAdmin(admin.ModelAdmin):
    """Gestion des tickets de support"""
    list_display = ('id', 'subject_preview', 'user', 'priority', 'priority_colored', 'status', 'status_colored', 'created_at', 'last_activity')
    list_editable = ('status', 'priority')
    search_fields = ('subject', 'message', 'user__username', 'user__email')
    list_editable = ('status', 'priority')
    readonly_fields = ('created_at', 'updated_at', 'ticket_id_display')
    inlines = [TicketResponseInline]
    date_hierarchy = 'created_at'
    fieldsets = (
        ('Informations du ticket', {
            'fields': ('ticket_id_display', 'user', 'subject', 'message')
        }),
        ('Statut et priorité', {
            'fields': ('status', 'priority')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def subject_preview(self, obj):
        return obj.subject[:50] + '...' if len(obj.subject) > 50 else obj.subject
    subject_preview.short_description = 'Sujet'
    
    def priority_colored(self, obj):
        colors = {
            'low': 'gray',
            'medium': 'blue',
            'high': 'orange',
            'urgent': 'red'
        }
        labels = {
            'low': 'Basse',
            'medium': 'Moyenne',
            'high': 'Haute',
            'urgent': 'Urgente'
        }
        return format_html(
            '<span style="background: {}; color: white; padding: 3px 8px; border-radius: 3px; font-weight: bold;">{}</span>',
            colors.get(obj.priority, 'gray'),
            labels.get(obj.priority, obj.priority)
        )
    priority_colored.short_description = 'Priorité'
    
    def status_colored(self, obj):
        colors = {
            'open': 'green',
            'in_progress': 'blue',
            'resolved': 'orange',
            'closed': 'gray'
        }
        labels = {
            'open': 'Ouvert',
            'in_progress': 'En cours',
            'resolved': 'Résolu',
            'closed': 'Fermé'
        }
        return format_html(
            '<span style="background: {}; color: white; padding: 3px 8px; border-radius: 3px;">{}</span>',
            colors.get(obj.status, 'gray'),
            labels.get(obj.status, obj.status)
        )
    status_colored.short_description = 'Statut'
    
    def last_activity(self, obj):
        if obj.responses.exists():
            last_response = obj.responses.latest('created_at')
            return format_html('{}<br><small>{}</small>', 
                             last_response.created_at.strftime('%d/%m/%Y %H:%M'),
                             last_response.user.username)
        return obj.updated_at.strftime('%d/%m/%Y %H:%M')
    last_activity.short_description = 'Dernière activité'
    
    def ticket_id_display(self, obj):
        return format_html('<strong>#{}</strong>', obj.id)
    ticket_id_display.short_description = 'ID du ticket'
    
    actions = ['mark_in_progress', 'mark_resolved', 'mark_closed']
    
    def mark_in_progress(self, request, queryset):
        queryset.update(status='in_progress')
        self.message_user(request, f"{queryset.count()} tickets marqués en cours.")
    mark_in_progress.short_description = "Marquer en cours"
    
    def mark_resolved(self, request, queryset):
        queryset.update(status='resolved')
        self.message_user(request, f"{queryset.count()} tickets marqués résolus.")
    mark_resolved.short_description = "Marquer résolu"
    
    def mark_closed(self, request, queryset):
        queryset.update(status='closed')
        self.message_user(request, f"{queryset.count()} tickets fermés.")
    mark_closed.short_description = "Fermer les tickets"

@admin.register(TicketResponse)
class TicketResponseAdmin(admin.ModelAdmin):
    """Gestion des réponses aux tickets"""
    list_display = ('ticket', 'user', 'message_preview', 'is_staff_response', 'created_at')
    list_filter = ('is_staff_response', 'created_at')
    search_fields = ('message', 'user__username', 'ticket__subject')
    readonly_fields = ('created_at',)
    autocomplete_fields = ('ticket', 'user')
    
    def message_preview(self, obj):
        return obj.message[:75] + '...' if len(obj.message) > 75 else obj.message
    message_preview.short_description = 'Message'
    
    def save_model(self, request, obj, form, change):
        if not obj.user_id:
            obj.user = request.user
        super().save_model(request, obj, form, change)
        # Mettre à jour le statut du ticket si c'est une réponse staff
        if obj.is_staff_response and obj.ticket.status == 'open':
            obj.ticket.status = 'in_progress'
            obj.ticket.save()

@admin.register(KnowledgeBaseArticle)
class KnowledgeBaseArticleAdmin(admin.ModelAdmin):
    """Gestion des articles de la base de connaissances"""
    list_display = ('title', 'views', 'is_published', 'created_at', 'updated_at', 'preview_link')
    list_filter = ('is_published', 'created_at')
    search_fields = ('title', 'content')
    list_editable = ('is_published',)
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('views', 'created_at', 'updated_at')
    fieldsets = (
        ('Informations', {
            'fields': ('title', 'slug', 'content')
        }),
        ('Statistiques', {
            'fields': ('views', 'is_published'),
            'classes': ('collapse',)
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def preview_link(self, obj):
        if obj.is_published and obj.slug:
            url = reverse('support:article_detail', args=[obj.slug])
            return format_html('<a href="{}" target="_blank">Voir l\'article</a>', url)
        return "-"
    preview_link.short_description = 'Aperçu'
    
    actions = ['publish_articles', 'unpublish_articles', 'reset_views']
    
    def publish_articles(self, request, queryset):
        queryset.update(is_published=True)
        self.message_user(request, f"{queryset.count()} articles publiés.")
    publish_articles.short_description = "Publier les articles"
    
    def unpublish_articles(self, request, queryset):
        queryset.update(is_published=False)
        self.message_user(request, f"{queryset.count()} articles dépubliés.")
    unpublish_articles.short_description = "Dépublier les articles"
    
    def reset_views(self, request, queryset):
        queryset.update(views=0)
        self.message_user(request, f"Compteurs de vues remis à zéro pour {queryset.count()} articles.")
    reset_views.short_description = "Réinitialiser les vues"