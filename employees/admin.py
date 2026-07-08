from django.contrib import admin
from .models import Department, Position, Shift, Employee

# Register your models here.
admin.site.register(Department)
admin.site.register(Position)
admin.site.register(Shift)
admin.site.register(Employee)
