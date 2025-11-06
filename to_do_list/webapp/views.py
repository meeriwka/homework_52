from django.shortcuts import render, get_object_or_404, redirect
from webapp.forms import TaskForm
from webapp.models import Task, STATUS_CHOICES



def tasks_list_view(request):
    tasks = Task.objects.all()
    context = {'tasks': tasks}
    return render(request, 'tasks_list.html', context)


def task_create_view(request, *args, **kwargs):
    if request.method == 'GET':
        form = TaskForm()
        context = {
            'STATUS_CHOICES': STATUS_CHOICES,
            'form': form
        }
        return render(request, 'task_create.html', context)
    elif request.method == 'POST':
        form = TaskForm(data=request.POST)
        if form.is_valid():
            task = Task.objects.create(
                description = form.cleaned_data['description'],
                full_description = form.cleaned_data['full_description'],
                status = form.cleaned_data['status'],
                deadline = form.cleaned_data['deadline'],
            )
            return redirect('task_detail', pk = task.pk)
        else:
            return render(request, 'task_create.html', {'form': form, 'STATUS_CHOICES': STATUS_CHOICES})


def task_delete_view(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'GET':
        return render(request, 'task_delete.html', {'task': task})
    elif request.method == 'POST':
        task.delete()
        return redirect('tasks_list')



def task_detail_view(request, pk):
    task = Task.objects.get(pk=pk)
    return render(request, 'task_detail.html', {'task': task})


def task_update_view(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'GET':
        form = TaskForm(initial={
                'description': task.description,
                'full_description': task.full_description,
                'status': task.status,
                'deadline': task.deadline
        })
        context = {
            'STATUS_CHOICES': STATUS_CHOICES,
            'task': task,
            'form': form
        }
        return render(request, 'task_update.html', context)
    elif request.method == 'POST':
        form = TaskForm(data=request.POST)
        if form.is_valid():
            task.description = form.cleaned_data['description']
            task.full_description = form.cleaned_data['full_description']
            task.status = form.cleaned_data['status']
            task.deadline = form.cleaned_data['deadline']
            task.save()
            return redirect('task_detail', pk = task.pk)
        else:
            return render(request, 'task_update.html', {'form': form, 'STATUS_CHOICES': STATUS_CHOICES})
