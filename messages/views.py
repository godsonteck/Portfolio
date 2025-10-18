from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Message
from .forms import MessageForm

@login_required
def inbox_view(request):
    # Get all conversations (messages where user is sender or receiver)
    conversations = Message.objects.filter(
        Q(sender=request.user) | Q(receiver=request.user)
    ).order_by('-created_at').distinct()

    # Group by conversation partner
    conversation_partners = {}
    for message in conversations:
        partner = message.receiver if message.sender == request.user else message.sender
        if partner not in conversation_partners:
            conversation_partners[partner] = message

    return render(request, 'messages/inbox.html', {
        'conversations': conversation_partners.values()
    })

@login_required
def conversation_view(request, username):
    from users.models import CustomUser
    partner = get_object_or_404(CustomUser, username=username)
    if partner == request.user:
        return redirect('inbox')

    # Get all messages between current user and partner
    messages_list = Message.objects.filter(
        (Q(sender=request.user) & Q(receiver=partner)) |
        (Q(sender=partner) & Q(receiver=request.user))
    ).order_by('created_at')

    # Mark messages as read
    Message.objects.filter(
        sender=partner,
        receiver=request.user,
        is_read=False
    ).update(is_read=True)

    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.receiver = partner
            message.save()
            return redirect('conversation', username=username)
    else:
        form = MessageForm()

    return render(request, 'messages/conversation.html', {
        'partner': partner,
        'messages': messages_list,
        'form': form
    })

@login_required
def send_message_view(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.save()
            messages.success(request, 'Message sent!')
            return redirect('conversation', username=message.receiver.username)
    else:
        form = MessageForm()
    return render(request, 'messages/send_message.html', {'form': form})
