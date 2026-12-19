
from django.shortcuts import render, get_object_or_404
from .models import Todo


def todo_list(request):
    todos = Todo.objects.all()

    context = {
        'todos': todos
    }

    return render(request, 'tasks/todo_list.html', context)


def todo_detail(request, pk):
    todo = get_object_or_404(Todo, pk=pk)

    context = {
        'todo': todo
    }

    return render(request, 'tasks/todo_detail.html', context)
