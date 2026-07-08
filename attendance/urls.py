from rest_framework.routers import DefaultRouter
from .views import AttendanceLogViewSet, DailyAttendanceSummaryViewSet

router = DefaultRouter()
router.register("attendance-logs", AttendanceLogViewSet)
router.register("daily-summaries", DailyAttendanceSummaryViewSet)

urlpatterns = router.urls
