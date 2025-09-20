from django import forms
from django.core.exceptions import ValidationError



class TaskAdminForm(forms.ModelForm):
    class Meta:
        from .models import Task
        model = Task
        fields = '__all__'

    def clean(self):
        cleaned = super().clean()
        employee = cleaned.get('employee')
        status = cleaned.get('status')

        if employee and status == self.Meta.model.Status.PENDING:
            qs = self.Meta.model.objects.filter(employee=employee, status=self.Meta.model.Status.PENDING)
            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.count() >= 5:
                raise ValidationError('Cannot assign more than 5 pending tasks to a single employee.')
        return cleaned
