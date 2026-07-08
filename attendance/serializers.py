from rest_framework import serializers
from .models import AttendanceLog, DailyAttendanceSummary


class AttendanceLogSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source="employee.full_name", read_only=True)

    class Meta:
        model = AttendanceLog
        fields = "__all__"


class DailyAttendanceSummarySerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source="employee.full_name", read_only=True)

    class Meta:
        model = DailyAttendanceSummary
        fields = "__all__"
