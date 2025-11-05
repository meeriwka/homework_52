from django.shortcuts import render
from webapp.models import Task


def tasks_list_view(request):
    tasks = Task.objects.all()
    context = {'tasks': tasks}
    return render(request, 'tasks_list.html', context)
