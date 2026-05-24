from django.db import models
from django.contrib.auth.models import User

class Habit(models.Model):
    TYPES = [
        ("workout", "Workout"),
        ("water", "Water"),
        ("running", "Running"),
        ("sleep", "Sleep"),
        ("reading", "Reading"),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    habit_type = models.CharField(max_length=20, choices=TYPES)
    streak = models.IntegerField(default=0)
    last_completed = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class HabitLog(models.Model):
    habit = models.ForeignKey(Habit, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    duration = models.IntegerField(default=0)