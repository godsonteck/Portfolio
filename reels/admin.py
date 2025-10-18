from django.contrib import admin
from .models import Reel, ReelLike, ReelComment, ReelView

@admin.register(Reel)
class ReelAdmin(admin.ModelAdmin):
    list_display = ('author', 'caption', 'created_at', 'views')
    list_filter = ('created_at',)
    search_fields = ('author__username', 'caption')

@admin.register(ReelLike)
class ReelLikeAdmin(admin.ModelAdmin):
    list_display = ('user', 'reel', 'created_at')
    list_filter = ('created_at',)

@admin.register(ReelComment)
class ReelCommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'reel', 'created_at')
    list_filter = ('created_at',)

@admin.register(ReelView)
class ReelViewAdmin(admin.ModelAdmin):
    list_display = ('user', 'reel', 'viewed_at')
    list_filter = ('viewed_at',)
