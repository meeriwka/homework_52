from django.urls import path
from webapp.views import tasks_list_view, task_create_view, task_delete_view, task_detail_view, task_update_view

urlpatterns = [
    path('', tasks_list_view, name='tasks_list'),
    path('tasks/add/', task_create_view, name='task_create'),
    path('task/<int:pk>/delete/', task_delete_view, name='task_delete'),
    path('task/<int:pk>/', task_detail_view, name='task_detail'),
    path('task/<int:pk>/update/', task_update_view, name='task_update'),
]