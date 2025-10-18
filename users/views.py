from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse
from .models import CustomUser, FriendRequest
from .forms import CustomUserCreationForm, UserProfileForm, UserSettingsForm

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'users/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'users/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def profile_view(request, username):
    user = get_object_or_404(CustomUser, username=username)
    posts = user.posts.all().order_by('-created_at')

    # Add liked status for each post
    for post in posts:
        post.is_liked = post.reactions.filter(user=request.user).exists()

    is_following = request.user.following.filter(id=user.id).exists() if request.user != user else False
    context = {
        'profile_user': user,
        'posts': posts,
        'is_following': is_following,
    }
    return render(request, 'users/profile.html', context)

@login_required
def edit_profile_view(request):
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile', username=request.user.username)
    else:
        form = UserProfileForm(instance=request.user)
    return render(request, 'users/edit_profile.html', {'form': form})

@login_required
def follow_user(request, username):
    user_to_follow = get_object_or_404(CustomUser, username=username)
    if request.user != user_to_follow:
        request.user.following.add(user_to_follow)
        messages.success(request, f'You are now following {user_to_follow.username}!')
    return redirect('profile', username=username)

@login_required
def unfollow_user(request, username):
    user_to_unfollow = get_object_or_404(CustomUser, username=username)
    request.user.following.remove(user_to_unfollow)
    messages.success(request, f'You have unfollowed {user_to_unfollow.username}.')
    return redirect('profile', username=username)

@login_required
def send_friend_request(request, username):
    to_user = get_object_or_404(CustomUser, username=username)
    if request.user != to_user:
        FriendRequest.objects.get_or_create(from_user=request.user, to_user=to_user)
        messages.success(request, f'Friend request sent to {to_user.username}!')
    return redirect('profile', username=username)

@login_required
def accept_friend_request(request, request_id):
    friend_request = get_object_or_404(FriendRequest, id=request_id, to_user=request.user)
    friend_request.accepted = True
    friend_request.save()
    request.user.friends.add(friend_request.from_user)
    friend_request.from_user.friends.add(request.user)
    messages.success(request, f'You are now friends with {friend_request.from_user.username}!')
    return redirect('friend_requests')

@login_required
def decline_friend_request(request, request_id):
    friend_request = get_object_or_404(FriendRequest, id=request_id, to_user=request.user)
    friend_request.declined = True
    friend_request.save()
    messages.info(request, f'Friend request from {friend_request.from_user.username} declined.')
    return redirect('friend_requests')

@login_required
def friend_list(request):
    friends = request.user.friends.all()
    return render(request, 'users/friend_list.html', {'friends': friends})

@login_required
def friend_requests(request):
    received_requests = FriendRequest.objects.filter(to_user=request.user, accepted=False, declined=False)
    return render(request, 'users/friend_requests.html', {'received_requests': received_requests})

@login_required
def user_settings(request):
    if request.method == 'POST':
        form = UserSettingsForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Settings updated successfully!')
            return redirect('settings')
    else:
        form = UserSettingsForm(instance=request.user)
    return render(request, 'users/settings.html', {'form': form})
