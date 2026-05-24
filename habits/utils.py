from datetime import date, timedelta
from .models import Habit

def update_streak(habit: Habit):
    today = date.today()

    if habit.last_completed == today:
        return

    if habit.last_completed == today - timedelta(days=1):
        habit.streak += 1
    else:
        habit.streak = 1

    habit.last_completed = today
    habit.save()