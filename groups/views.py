from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Group, GroupMembership, GroupPost, GroupPostLike, GroupPostComment
from .forms import GroupForm, GroupPostForm, GroupPostCommentForm

@login_required
def group_list(request):
    groups = Group.objects.all()
    user_groups = Group.objects.filter(groupmembership__user=request.user)
    return render(request, 'groups/group_list.html', {
        'groups': groups,
        'user_groups': user_groups
    })

@login_required
def group_detail(request, pk):
    group = get_object_or_404(Group, pk=pk)
    is_member = GroupMembership.objects.filter(user=request.user, group=group).exists()
    is_admin = GroupMembership.objects.filter(user=request.user, group=group, is_admin=True).exists()

    if group.is_private and not is_member:
        messages.error(request, "This is a private group. You need to be a member to view it.")
        return redirect('group_list')

    posts = GroupPost.objects.filter(group=group).order_by('-created_at')
    post_form = GroupPostForm()

    return render(request, 'groups/group_detail.html', {
        'group': group,
        'posts': posts,
        'is_member': is_member,
        'is_admin': is_admin,
        'post_form': post_form
    })

@login_required
def create_group(request):
    if request.method == 'POST':
        form = GroupForm(request.POST, request.FILES)
        if form.is_valid():
            group = form.save(commit=False)
            group.created_by = request.user
            group.save()
            # Add creator as admin member
            GroupMembership.objects.create(user=request.user, group=group, is_admin=True)
            messages.success(request, f'Group "{group.name}" created successfully!')
            return redirect('group_detail', pk=group.pk)
    else:
        form = GroupForm()
    return render(request, 'groups/create_group.html', {'form': form})

@login_required
@require_POST
def join_group(request, pk):
    group = get_object_or_404(Group, pk=pk)
    membership, created = GroupMembership.objects.get_or_create(user=request.user, group=group)
    if created:
        messages.success(request, f'You have joined {group.name}!')
    else:
        messages.info(request, 'You are already a member of this group.')
    return redirect('group_detail', pk=pk)

@login_required
@require_POST
def leave_group(request, pk):
    group = get_object_or_404(Group, pk=pk)
    membership = GroupMembership.objects.filter(user=request.user, group=group).first()
    if membership:
        membership.delete()
        messages.success(request, f'You have left {group.name}.')
    return redirect('group_detail', pk=pk)

@login_required
def create_group_post(request, pk):
    group = get_object_or_404(Group, pk=pk)
    is_member = GroupMembership.objects.filter(user=request.user, group=group).exists()

    if not is_member:
        messages.error(request, "You must be a member of this group to post.")
        return redirect('group_detail', pk=pk)

    if request.method == 'POST':
        form = GroupPostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.group = group
            post.author = request.user
            post.save()
            messages.success(request, 'Post created successfully!')
            return redirect('group_detail', pk=pk)
    else:
        form = GroupPostForm()
    return render(request, 'groups/create_group_post.html', {'form': form, 'group': group})

@login_required
@require_POST
def like_group_post(request, post_id):
    post = get_object_or_404(GroupPost, id=post_id)
    like, created = GroupPostLike.objects.get_or_create(user=request.user, post=post)
    if not created:
        like.delete()
    return JsonResponse({'likes_count': post.likes.count()})

@login_required
@require_POST
def comment_group_post(request, post_id):
    post = get_object_or_404(GroupPost, id=post_id)
    form = GroupPostCommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.user = request.user
        comment.post = post
        comment.save()
        return JsonResponse({
            'comment': {
                'user': comment.user.username,
                'content': comment.content,
                'created_at': comment.created_at.strftime('%b %d, %Y %H:%M')
            }
        })
    return JsonResponse({'error': 'Invalid comment'}, status=400)
