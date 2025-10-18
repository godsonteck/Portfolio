from django.contrib import admin
from .models import Post, Reaction, Comment

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('author', 'content', 'created_at', 'updated_at')
    search_fields = ('author__username', 'content')
    list_filter = ('created_at', 'updated_at')
    ordering = ('-created_at',)

@admin.register(Reaction)
class ReactionAdmin(admin.ModelAdmin):
    list_display = ('user', 'post', 'reaction_type', 'created_at')
    search_fields = ('user__username', 'post__content', 'reaction_type')
    list_filter = ('reaction_type', 'created_at')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author', 'post', 'content', 'created_at', 'updated_at')
    search_fields = ('author__username', 'post__content', 'content')
    list_filter = ('created_at', 'updated_at')
    ordering = ('-created_at',)
