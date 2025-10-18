from django.urls import path
from . import views

app_name = 'polls'

urlpatterns = [
    path('<int:poll_id>/vote/', views.vote_poll, name='vote_poll'),
    path('create/', views.create_poll, name='create_poll'),
]
