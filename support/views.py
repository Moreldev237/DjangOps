from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import SupportTicket, TicketResponse, KnowledgeBaseArticle
from .forms import SupportTicketForm, TicketResponseForm

@login_required
def ticket_list(request):
    tickets = SupportTicket.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'support/ticket_list.html', {'tickets': tickets})

@login_required
def ticket_detail(request, ticket_id):
    ticket = get_object_or_404(SupportTicket, id=ticket_id)
    responses = ticket.responses.all()
    if request.method == 'POST':
        form = TicketResponseForm(request.POST)
        if form.is_valid():
            response = form.save(commit=False)
            response.ticket = ticket
            response.user = request.user
            response.save()
            return redirect('support:ticket_detail', ticket_id=ticket.id)
    else:
        form = TicketResponseForm()
    return render(request, 'support/ticket_detail.html', {'ticket': ticket, 'responses': responses, 'form': form})

@login_required
def ticket_create(request):
    if request.method == 'POST':
        form = SupportTicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.user = request.user
            ticket.save()
            return redirect('support:ticket_list')
    else:
        form = SupportTicketForm()
    return render(request, 'support/ticket_create.html', {'form': form})

def article_list(request):
    articles = KnowledgeBaseArticle.objects.filter(is_published=True).order_by('-created_at')
    return render(request, 'support/article_list.html', {'articles': articles})

def article_detail(request, slug):
    article = get_object_or_404(KnowledgeBaseArticle, slug=slug, is_published=True)
    article.views += 1
    article.save()
    return render(request, 'support/article_detail.html', {'article': article})