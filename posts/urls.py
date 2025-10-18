from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('create/', views.create_post_view, name='create_post'),
    path('post/<int:post_id>/', views.post_detail_view, name='post_detail'),
    path('post/<int:post_id>/react/', views.react_post, name='react_post'),
    path('post/<int:post_id>/delete/', views.delete_post_view, name='delete_post'),
]
