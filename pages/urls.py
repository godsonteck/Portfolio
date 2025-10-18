from django.urls import path
from . import views

urlpatterns = [
    path('', views.page_list, name='page_list'),
    path('create/', views.create_page, name='create_page'),
    path('my-pages/', views.my_pages, name='my_pages'),
    path('<int:pk>/', views.page_detail, name='page_detail'),
    path('<int:pk>/edit/', views.edit_page, name='edit_page'),
    path('<int:pk>/post/', views.create_page_post, name='create_page_post'),
    path('<int:pk>/follow/', views.follow_page, name='follow_page'),
    path('<int:pk>/unfollow/', views.unfollow_page, name='unfollow_page'),
]
