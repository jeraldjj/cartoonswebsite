from django.db import models
from django.contrib.auth.models import User

class Show(models.Model):
    title = models.CharField(max_length=200)
    genre = models.CharField(max_length=100)
    description = models.TextField()
    age_rating = models.CharField(max_length=10)
    image = models.ImageField(upload_to='show_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    votes = models.IntegerField(default=0)
    voters = models.ManyToManyField(User, related_name='voted_shows', blank=True)

    def __str__(self):
        return self.title

class Review(models.Model):
    show = models.ForeignKey(Show, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comment = models.TextField()
    posted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user.username} - {self.show.title}'