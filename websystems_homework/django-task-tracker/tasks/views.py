from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Task


@login_required
def home_page(request):
    incomplete_tasks = Task.objects.filter(user=request.user, completed=False)
    return render(request, 'home.html', {'tasks': incomplete_tasks})


@login_required
def add_task(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        if title:
            Task.objects.create(title=title, user=request.user)
    return redirect('/')


@login_required
def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.completed = True
    task.save()
    return redirect('/')
