from rest_framework import viewsets
from .models import Department, Position, Shift, Employee
from .serializers import (
    DepartmentSerializer,
    PositionSerializer,
    ShiftSerializer,
    EmployeeSerializer,
)


class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


class PositionViewSet(viewsets.ModelViewSet):
    queryset = Position.objects.all()
    serializer_class = PositionSerializer


class ShiftViewSet(viewsets.ModelViewSet):
    queryset = Shift.objects.all()
    serializer_class = ShiftSerializer


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    filterset_fields = [
        "department",
        "status",
    ]  # allows ?department=2&status=active in the URL
