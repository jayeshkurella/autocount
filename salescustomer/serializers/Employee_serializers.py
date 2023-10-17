from rest_framework import serializers
from salescustomer.models.Employee_model import Employee

class employeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = '__all__'
