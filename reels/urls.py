from django.urls import path
from . import views

urlpatterns = [
    path('', views.reel_list, name='reel_list'),
    path('feed/', views.reel_feed, name='reel_feed'),
    path('create/', views.create_reel, name='create_reel'),
    path('<int:pk>/', views.reel_detail, name='reel_detail'),
    path('<int:pk>/like/', views.like_reel, name='like_reel'),
    path('<int:pk>/comment/', views.comment_reel, name='comment_reel'),
]
