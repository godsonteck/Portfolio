from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Reel, ReelLike, ReelComment, ReelView
from .forms import ReelForm, ReelCommentForm

@login_required
def reel_list(request):
    reels = Reel.objects.all().order_by('-created_at')
    return render(request, 'reels/reel_list.html', {'reels': reels})

@login_required
def reel_detail(request, pk):
    reel = get_object_or_404(Reel, pk=pk)

    # Record view if not already viewed by this user
    ReelView.objects.get_or_create(user=request.user, reel=reel)

    # Update view count
    reel.views = ReelView.objects.filter(reel=reel).count()
    reel.save()

    is_liked = ReelLike.objects.filter(user=request.user, reel=reel).exists()
    comments = ReelComment.objects.filter(reel=reel).order_by('-created_at')

    return render(request, 'reels/reel_detail.html', {
        'reel': reel,
        'is_liked': is_liked,
        'comments': comments,
        'comment_form': ReelCommentForm()
    })

@login_required
def create_reel(request):
    if request.method == 'POST':
        form = ReelForm(request.POST, request.FILES)
        if form.is_valid():
            reel = form.save(commit=False)
            reel.author = request.user
            reel.save()
            messages.success(request, 'Reel created successfully!')
            return redirect('reel_detail', pk=reel.pk)
    else:
        form = ReelForm()
    return render(request, 'reels/create_reel.html', {'form': form})

@login_required
@require_POST
def like_reel(request, pk):
    reel = get_object_or_404(Reel, pk=pk)
    like, created = ReelLike.objects.get_or_create(user=request.user, reel=reel)
    if not created:
        like.delete()
    return JsonResponse({'likes_count': reel.likes.count()})

@login_required
@require_POST
def comment_reel(request, pk):
    reel = get_object_or_404(Reel, pk=pk)
    form = ReelCommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.user = request.user
        comment.reel = reel
        comment.save()
        return JsonResponse({
            'comment': {
                'user': comment.user.username,
                'content': comment.content,
                'created_at': comment.created_at.strftime('%b %d, %Y %H:%M')
            }
        })
    return JsonResponse({'error': 'Invalid comment'}, status=400)

@login_required
def reel_feed(request):
    # Get reels from users that the current user follows
    following_users = request.user.following.all()
    reels = Reel.objects.filter(author__in=following_users).order_by('-created_at')
    return render(request, 'reels/reel_feed.html', {'reels': reels})
