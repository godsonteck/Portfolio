from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.utils import timezone
from django.db.models import Count
from django.db import models
from .models import Event, EventAttendance, EventInvitation
from .forms import EventForm, EventInvitationForm

@login_required
def event_list(request):
    upcoming_events = Event.objects.filter(start_date__gte=timezone.now()).order_by('start_date').annotate(attendee_count=Count('eventattendance', filter=models.Q(eventattendance__status='going')))
    past_events = Event.objects.filter(end_date__lt=timezone.now()).order_by('-start_date').annotate(attendee_count=Count('eventattendance', filter=models.Q(eventattendance__status='going')))
    user_events = Event.objects.filter(eventattendance__user=request.user).distinct()

    return render(request, 'events/event_list.html', {
        'upcoming_events': upcoming_events,
        'past_events': past_events,
        'user_events': user_events
    })

@login_required
def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)
    attendance = EventAttendance.objects.filter(user=request.user, event=event).first()
    is_creator = event.created_by == request.user

    # Check if user can view private event
    if event.is_private and not attendance and not is_creator:
        messages.error(request, "This is a private event. You need an invitation to view it.")
        return redirect('event_list')

    attendees = EventAttendance.objects.filter(event=event, status='going')
    invitations = EventInvitation.objects.filter(event=event)

    return render(request, 'events/event_detail.html', {
        'event': event,
        'attendance': attendance,
        'is_creator': is_creator,
        'attendees': attendees,
        'invitations': invitations
    })

@login_required
def create_event(request):
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            event = form.save(commit=False)
            event.created_by = request.user
            event.save()
            # Creator automatically attends
            EventAttendance.objects.create(user=request.user, event=event, status='going')
            messages.success(request, f'Event "{event.title}" created successfully!')
            return redirect('event_detail', pk=event.pk)
    else:
        form = EventForm()
    return render(request, 'events/create_event.html', {'form': form})

@login_required
@require_POST
def attend_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    status = request.POST.get('status', 'going')

    attendance, created = EventAttendance.objects.get_or_create(
        user=request.user,
        event=event,
        defaults={'status': status}
    )

    if not created:
        attendance.status = status
        attendance.save()

    messages.success(request, f'You are {status} to attend {event.title}!')
    return redirect('event_detail', pk=pk)

@login_required
@require_POST
def unattend_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    attendance = EventAttendance.objects.filter(user=request.user, event=event).first()
    if attendance:
        attendance.delete()
        messages.success(request, f'You are no longer attending {event.title}.')
    return redirect('event_detail', pk=pk)

@login_required
def invite_to_event(request, pk):
    event = get_object_or_404(Event, pk=pk)

    if event.created_by != request.user:
        messages.error(request, "Only the event creator can send invitations.")
        return redirect('event_detail', pk=pk)

    if request.method == 'POST':
        form = EventInvitationForm(request.POST, user=request.user)
        if form.is_valid():
            invited_users = form.cleaned_data['invited_users']
            for user in invited_users:
                EventInvitation.objects.get_or_create(
                    event=event,
                    invited_user=user,
                    invited_by=request.user,
                    defaults={'status': 'pending'}
                )
            messages.success(request, f'Invitations sent to {len(invited_users)} users!')
            return redirect('event_detail', pk=pk)
    else:
        form = EventInvitationForm(user=request.user)

    return render(request, 'events/invite_to_event.html', {
        'form': form,
        'event': event
    })

@login_required
@require_POST
def respond_invitation(request, invitation_id):
    invitation = get_object_or_404(EventInvitation, id=invitation_id, invited_user=request.user)
    response = request.POST.get('response')

    if response == 'accept':
        invitation.status = 'accepted'
        # Create attendance record
        EventAttendance.objects.get_or_create(
            user=request.user,
            event=invitation.event,
            defaults={'status': 'going'}
        )
    elif response == 'decline':
        invitation.status = 'declined'

    invitation.save()
    messages.success(request, f'Invitation {response}ed!')
    return redirect('event_detail', pk=invitation.event.pk)
