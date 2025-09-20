from django.db import models
from django.utils import timezone
from datetime import date

class Employee(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)
    joining_date = models.DateField(default=timezone.now)

    def __str__(self):
        return f"{self.name} <{self.email}>"

    def pending_tasks_count(self):

        return self.tasks.filter(status=Task.Status.PENDING).count() if hasattr(self, 'tasks') else 0

    class Meta:
        ordering = ('name',)


class Task(models.Model):
    class Status(models.TextChoices):
        PENDING = 'P', 'Pending'
        IN_PROGRESS = 'I', 'In Progress'
        COMPLETED = 'C', 'Completed'

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    due_date = models.DateField()
    status = models.CharField(max_length=1, choices=Status.choices, default=Status.PENDING)
    
    employee = models.ForeignKey(Employee, related_name='tasks', on_delete=models.CASCADE)

    def __str__(self):
        return self.title

    @property
    def days_left(self):

        if not self.due_date:
            return None
        return (self.due_date - date.today()).days

    def clean(self):

        from django.core.exceptions import ValidationError
        super().clean()
        if self.status == self.Status.PENDING and self.employee:
            qs = Task.objects.filter(employee=self.employee, status=self.Status.PENDING)
            if self.pk:
                qs = qs.exclude(pk=self.pk)
            if qs.count() >= 5:
                raise ValidationError({'employee': 'This employee already has 5 pending tasks.'})

    class Meta:
        ordering = ('-due_date', 'title')

