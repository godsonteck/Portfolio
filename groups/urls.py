from django.urls import path
from . import views

urlpatterns = [
    path('', views.group_list, name='group_list'),
    path('create/', views.create_group, name='create_group'),
    path('<int:pk>/', views.group_detail, name='group_detail'),
    path('<int:pk>/join/', views.join_group, name='join_group'),
    path('<int:pk>/leave/', views.leave_group, name='leave_group'),
    path('<int:pk>/create-post/', views.create_group_post, name='create_group_post'),
    path('post/<int:post_id>/like/', views.like_group_post, name='like_group_post'),
    path('post/<int:post_id>/comment/', views.comment_group_post, name='comment_group_post'),
]
