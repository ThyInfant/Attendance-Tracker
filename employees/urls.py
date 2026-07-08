from rest_framework.routers import DefaultRouter
from .views import DepartmentViewSet, PositionViewSet, ShiftViewSet, EmployeeViewSet

router = DefaultRouter()
router.register("departments", DepartmentViewSet)
router.register("positions", PositionViewSet)
router.register("shifts", ShiftViewSet)
router.register("employees", EmployeeViewSet)

urlpatterns = router.urls
