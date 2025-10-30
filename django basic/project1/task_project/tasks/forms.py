from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    due_date=forms.DateField(required=False,widget=forms.DateInput(attrs={'type':'date'}))

    class Meta:
        model=Task
        fields=['title', 'description', 'due_date', 'completed']
        widgets={
            "title":forms.TextInput(attrs={"placeholder":"Task title","class":"input"}),
            "description":forms.Textarea(attrs={"rows":3,"class":"textarea"}),
        }










