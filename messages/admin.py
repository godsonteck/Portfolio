from django.contrib import admin
from .models import Message

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('sender', 'receiver', 'content', 'created_at', 'is_read')
    search_fields = ('sender__username', 'receiver__username', 'content')
    list_filter = ('created_at', 'is_read')
    ordering = ('-created_at',)
