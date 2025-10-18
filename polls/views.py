from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.utils import timezone
from .models import Poll, PollOption, PollVote

@login_required
@require_POST
def vote_poll(request, poll_id):
    poll = get_object_or_404(Poll, id=poll_id)
    option_id = request.POST.get('option_id')

    if not option_id:
        return JsonResponse({'success': False, 'message': 'Please select an option.'})

    try:
        option = PollOption.objects.get(id=option_id, poll=poll)
    except PollOption.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Invalid option selected.'})

    # Check if user already voted
    existing_vote = PollVote.objects.filter(user=request.user, poll=poll).first()
    if existing_vote:
        return JsonResponse({'success': False, 'message': 'You have already voted in this poll.'})

    # Create vote
    PollVote.objects.create(user=request.user, poll=poll, option=option)

    # Update vote count
    option.votes += 1
    option.save()

    return JsonResponse({'success': True, 'message': 'Your vote has been recorded!'})

@login_required
@require_POST
def create_poll(request):
    if request.method == 'POST':
        question = request.POST.get('question')
        options = request.POST.get('options')
        expires_at = request.POST.get('expires_at')

        if not question or not options:
            messages.error(request, 'Question and options are required.')
            return redirect('create_post')

        # Create post first
        from posts.models import Post
        post = Post.objects.create(
            author=request.user,
            content=question,
            is_poll=True
        )

        # Create poll
        poll = Poll.objects.create(
            post=post,
            question=question,
            expires_at=expires_at if expires_at else None
        )

        # Create options
        for option_text in options.strip().split('\n'):
            option_text = option_text.strip()
            if option_text:
                PollOption.objects.create(poll=poll, text=option_text)

        messages.success(request, 'Poll created successfully!')
        return redirect('post_detail', pk=post.pk)

    return redirect('create_post')
