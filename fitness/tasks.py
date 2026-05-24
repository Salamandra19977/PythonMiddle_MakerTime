from celery import shared_task
from datetime import date

from habits.models import Habit

@shared_task
def reset_missed_streaks():
    for habit in Habit.objects.all():
        if habit.last_completed:
            delta = (date.today() - habit.last_completed).days

            if delta > 1:
                habit.streak = 0
                habit.save()
