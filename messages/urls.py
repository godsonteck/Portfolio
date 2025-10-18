from django.urls import path
from . import views

urlpatterns = [
    path('inbox/', views.inbox_view, name='inbox'),
    path('conversation/<str:username>/', views.conversation_view, name='conversation'),
    path('send/', views.send_message_view, name='send_message'),
]
