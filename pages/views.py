from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Page, PagePost, PageFollower
from .forms import PageForm, PagePostForm

def page_list(request):
    pages = Page.objects.all().order_by('-created_at')
    search_query = request.GET.get('q')

    if search_query:
        pages = pages.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    context = {
        'pages': pages,
        'search_query': search_query,
    }
    return render(request, 'pages/page_list.html', context)

def page_detail(request, pk):
    page = get_object_or_404(Page, pk=pk)
    posts = page.posts.all().order_by('-created_at')
    is_following = False
    if request.user.is_authenticated:
        is_following = PageFollower.objects.filter(user=request.user, page=page).exists()

    context = {
        'page': page,
        'posts': posts,
        'is_following': is_following,
    }
    return render(request, 'pages/page_detail.html', context)

@login_required
def create_page(request):
    if request.method == 'POST':
        form = PageForm(request.POST, request.FILES)
        if form.is_valid():
            page = form.save(commit=False)
            page.created_by = request.user
            page.save()
            messages.success(request, 'Page created successfully!')
            return redirect('page_detail', pk=page.pk)
    else:
        form = PageForm()
    return render(request, 'pages/create_page.html', {'form': form})

@login_required
def edit_page(request, pk):
    page = get_object_or_404(Page, pk=pk, created_by=request.user)
    if request.method == 'POST':
        form = PageForm(request.POST, request.FILES, instance=page)
        if form.is_valid():
            form.save()
            messages.success(request, 'Page updated successfully!')
            return redirect('page_detail', pk=page.pk)
    else:
        form = PageForm(instance=page)
    return render(request, 'pages/edit_page.html', {'form': form, 'page': page})

@login_required
def create_page_post(request, pk):
    page = get_object_or_404(Page, pk=pk, created_by=request.user)
    if request.method == 'POST':
        form = PagePostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.page = page
            post.author = request.user
            post.save()
            messages.success(request, 'Post created successfully!')
            return redirect('page_detail', pk=page.pk)
    else:
        form = PagePostForm()
    return render(request, 'pages/create_page_post.html', {'form': form, 'page': page})

@login_required
def follow_page(request, pk):
    page = get_object_or_404(Page, pk=pk)
    follower, created = PageFollower.objects.get_or_create(user=request.user, page=page)
    if created:
        messages.success(request, f'You are now following {page.name}!')
    else:
        messages.info(request, f'You are already following {page.name}.')
    return redirect('page_detail', pk=page.pk)

@login_required
def unfollow_page(request, pk):
    page = get_object_or_404(Page, pk=pk)
    try:
        follower = PageFollower.objects.get(user=request.user, page=page)
        follower.delete()
        messages.success(request, f'You have unfollowed {page.name}.')
    except PageFollower.DoesNotExist:
        messages.error(request, 'You are not following this page.')
    return redirect('page_detail', pk=page.pk)

@login_required
def my_pages(request):
    pages = Page.objects.filter(created_by=request.user).order_by('-created_at')
    return render(request, 'pages/my_pages.html', {'pages': pages})
