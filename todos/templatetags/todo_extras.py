from django import template

from todos.models import Todo

register = template.Library()

@register.simple_tag
def pending_count():
    return Todo.objects.filter(completed=False).count()

@register.inclusion_tag("todos/partials/stats.html")
def todo_stats():
    total = Todo.objects.count()
    completed = Todo.objects.filter(completed=True).count()
    pending = Todo.objects.filter(completed=False).count()
    return {
        "total": total,
        "completed": completed,
        "pending": pending,
    }

@register.filter
def status_class(completed):
    return "bg-green-100 text-green-700" if completed else "bg-yellow-100 text-yellow-700"
