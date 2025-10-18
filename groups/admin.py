from django.contrib import admin
from .models import Group, GroupMembership, GroupPost, GroupPostLike, GroupPostComment

@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_by', 'is_private', 'created_at')
    list_filter = ('is_private', 'created_at')
    search_fields = ('name', 'description')

@admin.register(GroupMembership)
class GroupMembershipAdmin(admin.ModelAdmin):
    list_display = ('user', 'group', 'is_admin', 'joined_at')
    list_filter = ('is_admin', 'joined_at')

@admin.register(GroupPost)
class GroupPostAdmin(admin.ModelAdmin):
    list_display = ('author', 'group', 'created_at')
    list_filter = ('created_at',)

@admin.register(GroupPostLike)
class GroupPostLikeAdmin(admin.ModelAdmin):
    list_display = ('user', 'post', 'created_at')

@admin.register(GroupPostComment)
class GroupPostCommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'post', 'created_at')
