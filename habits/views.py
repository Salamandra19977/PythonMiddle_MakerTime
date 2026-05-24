from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Habit
from .utils import update_streak
from .models import HabitLog

@login_required
def habits_list(request):
    habits = Habit.objects.filter(user=request.user)
    return render(request, "habits/list.html", {"habits": habits})


@login_required
def create_habit(request):
    if request.method == "POST":
        name = request.POST["name"]
        habit_type = request.POST["habit_type"]

        Habit.objects.create(
            user=request.user,
            name=name,
            habit_type=habit_type
        )
        return redirect("habits_list")

    return render(request, "habits/create.html")


@login_required
def delete_habit(request, id):
    Habit.objects.filter(id=id, user=request.user).delete()
    return redirect("habits_list")


@login_required
def done_today(request, id):
    habit = get_object_or_404(Habit, id=id, user=request.user)

    update_streak(habit)
    HabitLog.objects.create(habit=habit)

    return redirect("habits_list")