from rest_framework import viewsets
from .models import AttendanceLog, DailyAttendanceSummary
from .serializers import AttendanceLogSerializer, DailyAttendanceSummarySerializer


class AttendanceLogViewSet(viewsets.ReadOnlyModelViewSet):
    # Read-only on purpose: logs are created by the device ingestion endpoint (next session),
    # not manually through this API.
    queryset = AttendanceLog.objects.all()
    serializer_class = AttendanceLogSerializer
    filterset_fields = ["employee", "device", "punch_type"]


class DailyAttendanceSummaryViewSet(viewsets.ReadOnlyModelViewSet):
    # Also read-only — these rows are computed by Celery, not created via API.
    queryset = DailyAttendanceSummary.objects.all()
    serializer_class = DailyAttendanceSummarySerializer
    filterset_fields = ["employee", "date", "status"]
