from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db import models
from datetime import timedelta
from .models import Story, StoryView
from .forms import StoryForm

@login_required
def create_story_view(request):
    if request.method == 'POST':
        form = StoryForm(request.POST, request.FILES)
        if form.is_valid():
            story = form.save(commit=False)
            story.author = request.user
            story.expires_at = timezone.now() + timedelta(hours=24)  # Stories expire in 24 hours
            story.save()
            messages.success(request, 'Story created successfully!')
            return redirect('stories')
    else:
        form = StoryForm()
    return render(request, 'stories/create_story.html', {'form': form})

@login_required
def stories_view(request):
    # Get active stories from users that the current user follows, plus their own
    following_users = request.user.following.all()
    stories = Story.objects.filter(
        models.Q(author__in=following_users) | models.Q(author=request.user),
        expires_at__gt=timezone.now()
    ).order_by('-created_at').distinct()

    # Mark stories as viewed
    for story in stories:
        if story.author != request.user:
            StoryView.objects.get_or_create(user=request.user, story=story)

    return render(request, 'stories/story_list.html', {'stories': stories})

@login_required
def story_detail_view(request, story_id):
    story = get_object_or_404(Story, id=story_id, expires_at__gt=timezone.now())
    # Mark as viewed if not already
    if story.author != request.user:
        StoryView.objects.get_or_create(user=request.user, story=story)
    return render(request, 'stories/view_story.html', {'story': story})

@login_required
def delete_story_view(request, story_id):
    story = get_object_or_404(Story, id=story_id, author=request.user)
    story.delete()
    messages.success(request, 'Story deleted successfully!')
    return redirect('stories')
