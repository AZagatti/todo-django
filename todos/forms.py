from django import forms

from .models import Todo

INPUT_CLASSES = (
    "block w-full rounded-lg border border-gray-300 bg-white px-4 py-2.5 "
    "text-teal-900 placeholder-gray-400 text-sm "
    "focus:border-teal-500 focus:outline-none focus:ring-2 focus:ring-teal-500 focus:ring-offset-1 "
    "transition-colors duration-150"
)

TEXTAREA_CLASSES = (
    "block w-full rounded-lg border border-gray-300 bg-white px-4 py-2.5 "
    "text-teal-900 placeholder-gray-400 text-sm resize-none "
    "focus:border-teal-500 focus:outline-none focus:ring-2 focus:ring-teal-500 focus:ring-offset-1 "
    "transition-colors duration-150"
)


class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ["title", "description"]
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": INPUT_CLASSES,
                    "placeholder": "What needs to be done?",
                    "autofocus": True,
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "class": TEXTAREA_CLASSES,
                    "rows": 3,
                    "placeholder": "Add more details (optional)…",
                }
            ),
        }
