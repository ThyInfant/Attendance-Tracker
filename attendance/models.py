from django.db import models
from employees.models import Employee
from devices.models import Device


class AttendanceLog(models.Model):
    PUNCH_TYPE_CHOICES = [
        ("in", "Check in"),
        ("out", "Check out"),
    ]

    employee = models.ForeignKey(
        Employee, on_delete=models.CASCADE, related_name="attendance_logs"
    )
    device = models.ForeignKey(
        Device, on_delete=models.SET_NULL, null=True, related_name="attendance_logs"
    )
    timestamp = models.DateTimeField()
    punch_type = models.CharField(max_length=3, choices=PUNCH_TYPE_CHOICES)

    raw_payload = models.JSONField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-timestamp"]

    def __str__(self):
        return f"{self.employee} - {self.punch_type} @ {self.timestamp}"


class DailyAttendanceSummary(models.Model):
    STATUS_CHOICES = [
        ("present", "Present"),
        ("late", "Late"),
        ("absent", "Absent"),
        ("half_day", "Half day"),
    ]

    employee = models.ForeignKey(
        Employee, on_delete=models.CASCADE, related_name="daily_summaries"
    )
    date = models.DateField()
    first_in = models.DateTimeField(blank=True, null=True)
    last_out = models.DateTimeField(blank=True, null=True)
    total_hours = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="absent")

    class Meta:
        unique_together = ("employee", "date")

    def __str__(self):
        return f"{self.employee} - {self.date} - {self.status}"
