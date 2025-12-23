from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import datetime

class Question(models.Model):
    title = models.CharField(max_length=200)
    description_short = models.CharField(max_length=300)
    description_full = models.TextField()
    image = models.ImageField(upload_to='questions/', blank=True, null=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(default=timezone.now)
    lifetime_seconds = 500

    def is_expired(self):
        return timezone.now() > self.created_at + datetime.timedelta(seconds=self.lifetime_seconds)

    def __str__(self):
        return self.title

class Vote(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice = models.BooleanField()  # True = "за", False = "против"
    voted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'question')

