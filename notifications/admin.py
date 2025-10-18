from django.contrib import admin
from .models import Notification

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('user', 'notification_type', 'from_user', 'created_at', 'is_read')
    search_fields = ('user__username', 'from_user__username', 'notification_type')
    list_filter = ('notification_type', 'created_at', 'is_read')
    ordering = ('-created_at',)
