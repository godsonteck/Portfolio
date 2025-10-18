from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/edit/', views.edit_profile_view, name='edit_profile'),
    path('profile/<str:username>/', views.profile_view, name='profile'),
    path('follow/<str:username>/', views.follow_user, name='follow'),
    path('unfollow/<str:username>/', views.unfollow_user, name='unfollow'),
    path('friend-request/<str:username>/', views.send_friend_request, name='send_friend_request'),
    path('friend-requests/', views.friend_requests, name='friend_requests'),
    path('friend-request/<int:request_id>/accept/', views.accept_friend_request, name='accept_friend_request'),
    path('friend-request/<int:request_id>/decline/', views.decline_friend_request, name='decline_friend_request'),
    path('friends/', views.friend_list, name='friend_list'),
    path('settings/', views.user_settings, name='settings'),
]
