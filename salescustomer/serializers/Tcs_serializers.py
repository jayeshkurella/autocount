from rest_framework import serializers
from salescustomer.models.Tcs_model import TCS


class tcsSerializer(serializers.ModelSerializer):
    class Meta:
        model = TCS
        fields = '__all__'
