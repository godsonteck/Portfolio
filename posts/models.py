from django.db import models
from django.conf import settings

class Post(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='posts')
    content = models.TextField()
    image = models.ImageField(upload_to='posts/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_poll = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.author.username}: {self.content[:50]}"

    @property
    def reactions(self):
        return Reaction.objects.filter(post=self)

    class Meta:
        ordering = ['-created_at']

class Reaction(models.Model):
    REACTION_TYPES = [
        ('like', 'Like'),
        ('love', 'Love'),
        ('laugh', 'Laugh'),
        ('angry', 'Angry'),
        ('sad', 'Sad'),
        ('wow', 'Wow'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    reaction_type = models.CharField(max_length=20, choices=REACTION_TYPES, default='like')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'post')

    def __str__(self):
        return f"{self.user.username} reacted {self.reaction_type} to {self.post}"

    @property
    def emoji(self):
        emojis = {
            'like': '👍',
            'love': '❤️',
            'laugh': '😂',
            'angry': '😠',
            'sad': '😢',
            'wow': '😮',
        }
        return emojis.get(self.reaction_type, '👍')

class Comment(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.author.username}: {self.content[:50]}"

    class Meta:
        ordering = ['created_at']
