from django.urls import path
from . import views

urlpatterns = [
    path('', views.stories_view, name='stories'),
    path('create/', views.create_story_view, name='create_story'),
    path('<int:story_id>/', views.story_detail_view, name='story_detail'),
    path('<int:story_id>/delete/', views.delete_story_view, name='delete_story'),
]
