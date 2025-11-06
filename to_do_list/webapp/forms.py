from django import forms
from django.forms import widgets

from webapp.models import STATUS_CHOICES


class TaskForm(forms.Form):
    description = forms.CharField(max_length=100, required=True, label='Description')
    full_description = forms.CharField(max_length=500, required=False, label='Full description', widget=widgets.Textarea)
    status = forms.ChoiceField(choices=STATUS_CHOICES, required=True, label='Status')
    deadline = forms.DateField(required=True, label='Deadline')