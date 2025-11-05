from django.urls import path
from webapp.views import tasks_list_view, task_create_view

urlpatterns = [
    path('', tasks_list_view, name='tasks_list'),
    path('tasks/add/', task_create_view, name='task_create'),
]