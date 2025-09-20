from django.contrib import admin
from django.utils.html import format_html
from .models import Employee, Task
from .forms import TaskAdminForm

class TaskInline(admin.TabularInline):

    model = Task
    form = TaskAdminForm
    extra = 0
    fields = ('title', 'status', 'due_date', 'days_left_display')
    readonly_fields = ('days_left_display',)
    show_change_link = True

    def days_left_display(self, obj):
        if not obj or not obj.pk:
            return '-'
        days = obj.days_left
        if days is None:
            return '-'
        if days < 0:
            return f"Overdue by {-days} day(s)"
        return f"{days} day(s)"
    days_left_display.short_description = 'Days left'


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'department', 'joining_date', 'pending_tasks')
    search_fields = ('name', 'email', 'department')
    inlines = [TaskInline]

    def pending_tasks(self, obj):
        return obj.tasks.filter(status=Task.Status.PENDING).count()
    pending_tasks.short_description = 'Pending tasks'


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    form = TaskAdminForm
    list_display = ('title', 'get_employee_name', 'status', 'due_date', 'days_left_display')
    list_filter = ('status',)
    search_fields = ('title',)
    list_select_related = ('employee',)

    def get_employee_name(self, obj):
        return obj.employee.name if obj.employee else '-'
    get_employee_name.short_description = 'Employee'

    def days_left_display(self, obj):
        days = obj.days_left
        if days is None:
            return '-'
        if days < 0:
            return f"Overdue by {-days}"
        return f"{days}"
    days_left_display.admin_order_field = 'due_date'
    days_left_display.short_description = 'Days left'

