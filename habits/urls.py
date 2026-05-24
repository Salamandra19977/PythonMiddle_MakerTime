from django.urls import path

from .views import (
    habits_list,
    create_habit,
    delete_habit,
    done_today,
)

urlpatterns = [
    path("", habits_list, name="habits_list"),
    path("create/", create_habit, name="create_habit"),
    path("delete/<int:id>/", delete_habit, name="delete_habit"),
    path("done/<int:id>/", done_today, name="done_today"),
]