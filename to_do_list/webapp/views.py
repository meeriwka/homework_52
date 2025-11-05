from django.shortcuts import render
from webapp.models import Task, STATUS_CHOICES
from django.http import HttpResponseRedirect


def tasks_list_view(request):
    tasks = Task.objects.all()
    context = {'tasks': tasks}
    return render(request, 'tasks_list.html', context)


def task_create_view(request):
    if request.method == 'GET':
        context = {
            'STATUS_CHOICES': STATUS_CHOICES
        }
        return render(request, 'task_create.html', context)
    elif request.method == 'POST':
        description = request.POST.get('description')
        status = request.POST.get('status')
        deadline = request.POST.get('deadline')
        Task.objects.create(description=description, status=status, deadline=deadline)
        return HttpResponseRedirect('/')

