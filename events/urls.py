from django.urls import path
from . import views

urlpatterns = [
    path('', views.event_list, name='event_list'),
    path('create/', views.create_event, name='create_event'),
    path('<int:pk>/', views.event_detail, name='event_detail'),
    path('<int:pk>/attend/', views.attend_event, name='attend_event'),
    path('<int:pk>/unattend/', views.unattend_event, name='unattend_event'),
    path('<int:pk>/invite/', views.invite_to_event, name='invite_to_event'),
    path('invitation/<int:invitation_id>/respond/', views.respond_invitation, name='respond_invitation'),
]
