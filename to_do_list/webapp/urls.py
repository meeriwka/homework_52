from django.urls import path
from webapp.views import tasks_list_view

urlpatterns = [
    path('', tasks_list_view, name='tasks_list'),
]