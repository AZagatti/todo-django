from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Todo
from .forms import TodoForm


def todo_list(request):
    todos = Todo.objects.all()
    return render(request, "todos/todo_list.html", {"todos": todos})


def todo_create(request):
    if request.method == "POST":
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Todo created successfully")
            return redirect("todos:list")
    else:
        form = TodoForm()
    return render(request, "todos/todo_form.html", {"form": form})


def todo_update(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == "POST":
        form = TodoForm(request.POST, instance=todo)
        if form.is_valid():
            form.save()
            messages.success(request, "Todo updated successfully")
            return redirect("todos:list")
    else:
        form = TodoForm(instance=todo)
    return render(request, "todos/todo_form.html", {"form": form, "todo": todo})


def todo_delete(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == "POST":
        todo.delete()
        messages.success(request, "Todo deleted successfully")
        return redirect("todos:list")
    return render(request, "todos/todo_confirm_delete.html", {"todo": todo})


def todo_toggle(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == "POST":
        todo.completed = not todo.completed
        todo.save()
        return redirect("todos:list")
    return redirect("todos:list")
