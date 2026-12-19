

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Todo
from .forms import TodoForm


def todo_list(request):
    todos = Todo.objects.all()
    context = {'todos': todos}
    return render(request, 'tasks/todo_list.html', context)


def todo_detail(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    context = {'todo': todo}
    return render(request, 'tasks/todo_detail.html', context)


def todo_create(request):
    if request.method == 'POST':
        form = TodoForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Task created successfully!')
            return redirect('tasks:todo_list')

    else:
        form = TodoForm()

    return render(request, 'tasks/todo_form.html', {
        'form': form,
        'title': 'Create New Task'
    })

def todo_update(request, pk):
    todo = get_object_or_404(Todo, pk=pk)

    if request.method == 'POST':
        form = TodoForm(request.POST, instance=todo)

        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('tasks:todo_detail', pk=todo.pk)
    else:
        form = TodoForm(instance=todo)

    return render(request, 'tasks/todo_form.html', {
        'form': form,
        'title': 'Update Task'
    })

def todo_delete(request, pk):
    todo = get_object_or_404(Todo, pk=pk)

    if request.method == 'POST':
        todo.delete()
        messages.success(request, 'Task deleted successfully!')
        return redirect('tasks:todo_list')

    return render(request, 'tasks/todo_confirm_delete.html', {
        'todo': todo
    })