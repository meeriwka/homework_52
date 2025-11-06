from django.shortcuts import render, get_object_or_404, redirect
from webapp.models import Task, STATUS_CHOICES
from django.http import HttpResponseRedirect



def tasks_list_view(request):
    tasks = Task.objects.all()
    context = {'tasks': tasks}
    return render(request, 'tasks_list.html', context)


def task_create_view(request, *args, **kwargs):
    if request.method == 'GET':
        context = {
            'STATUS_CHOICES': STATUS_CHOICES
        }
        return render(request, 'task_create.html', context)
    elif request.method == 'POST':
        description = request.POST.get('description')
        status = request.POST.get('status')
        deadline = request.POST.get('deadline')
        task = Task.objects.create(description=description, status=status, deadline=deadline)
        return redirect('task_detail', pk = task.pk)


def task_delete_view(request, *args, pk, **kwargs):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('tasks_list')



def task_detail_view(request, pk):
    task = Task.objects.get(pk=pk)
    return render(request, 'task_detail.html', {'task': task})


def task_update_view(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'GET':
        context = {
            'STATUS_CHOICES': STATUS_CHOICES,
            'task': task
        }
        return render(request, 'task_update.html', context)
    elif request.method == 'POST':
        task.description = request.POST.get('description')
        task.status = request.POST.get('status')
        task.full_description = request.POST.get('full_description')
        task.deadline = request.POST.get('deadline')
        task.save()
        return redirect('task_detail', pk = task.pk)
