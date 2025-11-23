from rest_framework import serializers
from .models import Student
from employee.models import employees

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__"

class employeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = employees
        fields = "__all__"
        # serializers is actiually just managing crud functions for models!