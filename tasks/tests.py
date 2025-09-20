# from django.test import TestCase
# from django.core.exceptions import ValidationError
# from datetime import date, timedelta
#
# class TaskValidationTest(TestCase):
#     def setUp(self):
#         from .models import Employee, Task
#         self.emp = Employee.objects.create(name='Test', email='t@example.com', department='Dev')
#
#         for i in range(5):
#             Task.objects.create(
#                 title=f'T{i}',
#                 description='x',
#                 due_date=date.today() + timedelta(days=7),
#                 status=Task.Status.PENDING,
#                 employee=self.emp,
#             )
#
#     def test_cannot_assign_sixth_pending_task(self):
#         from .models import Task
#         t = Task(
#             title='T6',
#             due_date=date.today()+timedelta(days=1),
#             status=Task.Status.PENDING,
#             employee=self.emp,
#         )
#         # calling full_clean() triggers model.clean()
#         with self.assertRaises(ValidationError):
#             t.full_clean()
#
#     def test_non_pending_tasks_allowed(self):
#         from .models import Task
#
#         first = Task.objects.first()
#         first.status = Task.Status.IN_PROGRESS
#         first.save()
#         new_task = Task(
#             title='Tnew',
#             due_date=date.today()+timedelta(days=2),
#             status=Task.Status.PENDING,
#             employee=self.emp,
#         )
#
#         new_task.full_clean()
