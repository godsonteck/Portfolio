from django.contrib import admin
from .models import Poll, PollOption, PollVote

@admin.register(Poll)
class PollAdmin(admin.ModelAdmin):
    list_display = ('question', 'post', 'created_at', 'expires_at')
    list_filter = ('created_at', 'expires_at')

@admin.register(PollOption)
class PollOptionAdmin(admin.ModelAdmin):
    list_display = ('text', 'poll', 'votes')
    list_filter = ('poll',)

@admin.register(PollVote)
class PollVoteAdmin(admin.ModelAdmin):
    list_display = ('user', 'poll', 'option', 'voted_at')
    list_filter = ('voted_at',)
