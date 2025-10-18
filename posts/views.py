from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.db import models
from django.db.models import Q
from django.utils import timezone
from datetime import datetime
from .models import Post, Reaction, Comment
from .forms import PostForm, CommentForm
from polls.models import Poll, PollOption, PollVote
from notifications.models import Notification
from users.models import CustomUser
from groups.models import Group
from events.models import Event
from pages.models import Page
from marketplace.models import Product

@login_required
def home_view(request):
    # Show all posts on the home page
    posts = Post.objects.all().order_by('-created_at')

    # Add reaction status for each post
    for post in posts:
        post.user_reaction = post.reactions.filter(user=request.user).first()
        post.reactions_count = post.reactions.count()

    # Get recent stories (non-expired)
    from stories.models import Story
    stories = Story.objects.filter(expires_at__gt=timezone.now()).order_by('-created_at')[:10]

    # Get recent pages
    from pages.models import Page
    pages = Page.objects.all().order_by('-created_at')[:5]

    return render(request, 'posts/home.html', {
        'posts': posts,
        'stories': stories,
        'pages': pages
    })

@login_required
def create_post_view(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user

            # Check if it's a poll
            post_type = request.POST.get('post_type')
            if post_type == 'poll':
                post.is_poll = True
                post.save()

                # Create poll
                poll = Poll.objects.create(
                    post=post,
                    question=post.content,
                    expires_at=request.POST.get('expires_at') or None
                )

                # Create poll options
                options_text = request.POST.get('options', '').strip()
                if options_text:
                    options = [opt.strip() for opt in options_text.split('\n') if opt.strip()]
                    for option_text in options:
                        PollOption.objects.create(poll=poll, text=option_text)

                messages.success(request, 'Poll created successfully!')
            else:
                post.save()
                messages.success(request, 'Post created successfully!')

            return redirect('home')
    else:
        form = PostForm()
    return render(request, 'posts/create_post.html', {'form': form})

@login_required
def post_detail_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    comments = post.comments.all().order_by('-created_at')

    # Add reaction status for the post
    post.user_reaction = post.reactions.filter(user=request.user).first()
    post.reactions_count = post.reactions.count()

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.author = request.user
            comment.post = post
            comment.save()
            # Create notification for post author
            if post.author != request.user:
                Notification.objects.create(
                    user=post.author,
                    notification_type='comment',
                    from_user=request.user,
                    post=post
                )
            messages.success(request, 'Comment added!')
            return redirect('post_detail', post_id=post_id)
    else:
        form = CommentForm()
    return render(request, 'posts/post_detail.html', {
        'post': post,
        'comments': comments,
        'form': form
    })

@login_required
@require_POST
def react_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    reaction_type = request.POST.get('reaction_type', 'like')

    # Remove existing reaction if any
    existing_reaction = Reaction.objects.filter(user=request.user, post=post).first()
    if existing_reaction:
        if existing_reaction.reaction_type == reaction_type:
            # Same reaction clicked again - remove it
            existing_reaction.delete()
            return JsonResponse({
                'reacted': False,
                'reaction_type': None,
                'reactions_count': post.reactions.count()
            })
        else:
            # Different reaction - update it
            existing_reaction.reaction_type = reaction_type
            existing_reaction.save()
    else:
        # New reaction
        Reaction.objects.create(user=request.user, post=post, reaction_type=reaction_type)

    # Create notification for post author
    if post.author != request.user:
        Notification.objects.create(
            user=post.author,
            notification_type='reaction',
            from_user=request.user,
            post=post
        )

    return JsonResponse({
        'reacted': True,
        'reaction_type': reaction_type,
        'reactions_count': post.reactions.count()
    })

@login_required
def delete_post_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if post.author == request.user:
        post.delete()
        messages.success(request, 'Post deleted successfully!')
    return redirect('home')

@login_required
def search_view(request):
    query = request.GET.get('q', '').strip()
    results = {
        'users': [],
        'groups': [],
        'events': [],
        'pages': [],
        'products': [],
        'posts': [],
    }

    if query:
        # Search users
        results['users'] = CustomUser.objects.filter(
            Q(username__icontains=query) | Q(first_name__icontains=query) | Q(last_name__icontains=query)
        )[:10]

        # Search groups
        results['groups'] = Group.objects.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )[:10]

        # Search events
        results['events'] = Event.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )[:10]

        # Search pages
        results['pages'] = Page.objects.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )[:10]

        # Search products
        results['products'] = Product.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )[:10]

        # Search posts
        results['posts'] = Post.objects.filter(
            Q(content__icontains=query)
        ).select_related('author')[:10]

        # Add reaction status for each post
        for post in results['posts']:
            post.user_reaction = post.reactions.filter(user=request.user).first()
            post.reactions_count = post.reactions.count()

    context = {
        'query': query,
        'results': results,
    }
    return render(request, 'posts/search.html', context)
