from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

# Create your models here.

class CustomUser(AbstractUser):

    friends = models.ManyToManyField("self", symmetrical=True, blank=True)
    
    bio = models.TextField(
        max_length=500,
        blank=True,
        null=True,
        help_text="A short biography about your reading habit."
    )

    favorite_genre = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        help_text="Your favorite reading genre."
    )

    profile_picture = models.ImageField(
        upload_to='profile_pics/',
        blank=True, 
        null=True, 
        help_text="Upload a profile image."
    )

    def __str__(self):
        return self.username
    
class FriendRequest(models.Model):
    from_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name='sent_requests',
        on_delete=models.CASCADE
    )

    to_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name='requests_received',
        on_delete=models.CASCADE
    )
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"From {self.from_user} to {self.to_user}"