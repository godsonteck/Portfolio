from django.contrib import admin
from .models import Event, EventAttendance, EventInvitation

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'start_date', 'created_by', 'is_private')
    list_filter = ('start_date', 'is_private', 'created_at')
    search_fields = ('title', 'description', 'location')

@admin.register(EventAttendance)
class EventAttendanceAdmin(admin.ModelAdmin):
    list_display = ('user', 'event', 'status', 'joined_at')
    list_filter = ('status', 'joined_at')

@admin.register(EventInvitation)
class EventInvitationAdmin(admin.ModelAdmin):
    list_display = ('invited_user', 'event', 'status', 'invited_by', 'created_at')
    list_filter = ('status', 'created_at')
