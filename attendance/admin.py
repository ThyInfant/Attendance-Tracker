from django.contrib import admin
from .models import AttendanceLog, DailyAttendanceSummary

# Register your models here.
admin.site.register(AttendanceLog)
admin.site.register(DailyAttendanceSummary)
