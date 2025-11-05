from django.shortcuts import render
from webapp.models import Task


def tasks_list_view(request):
    tasks = Task.objects.all()
    context = {'tasks': tasks}
    return render(request, 'tasks_list.html', context)


def task_create_view(request):
    if request.method == 'GET':
        return render(request, 'task_create.html')
    if request.method == 'POST':
        description = request.POST.get('description')
        status = request.POST.get('status')
        deadline = request.POST.get('deadline')
        task = Task.objects.create(description=description, status=status, deadline=deadline)
        context = {'task': task}
    return render(request, 'tasks_list.html', context)

