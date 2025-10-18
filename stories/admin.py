from django.contrib import admin
from .models import Story, StoryView

@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = ('author', 'content', 'created_at', 'expires_at', 'is_expired')
    search_fields = ('author__username', 'content')
    list_filter = ('created_at', 'expires_at')
    ordering = ('-created_at',)

@admin.register(StoryView)
class StoryViewAdmin(admin.ModelAdmin):
    list_display = ('story', 'viewer', 'viewed_at')
    search_fields = ('story__author__username', 'viewer__username')
    list_filter = ('viewed_at',)
    ordering = ('-viewed_at',)
