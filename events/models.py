from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Event(models.Model):
    CATEGORY_CHOICES = [
        ('Arts', 'Arts'),
        ('Sports', 'Sports'),
        ('Hackathons', 'Hackathons'),
        ('Other', 'Other'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=200)
    capacity = models.PositiveIntegerField()
    results_summary = models.TextField(blank=True, null=True)
    winners = models.CharField(max_length=255, blank=True, null=True)
    is_published = models.BooleanField(default=False)

    def __str__(self):
        return self.title
        
    def is_full(self):
        return self.registration_set.count() >= self.capacity

class Registration(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    name = models.CharField(max_length=100, default='')
    college_id = models.CharField(max_length=50, default='')
    college_mail = models.EmailField(default='')
    semester = models.CharField(max_length=20, default='')
    department = models.CharField(max_length=100, default='')
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'event')

    def __str__(self):
        return f"{self.user.username} - {self.event.title}"
