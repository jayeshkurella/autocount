from rest_framework import serializers
from purchase.models.Tds_model import TDS
class tdsSerializer(serializers.ModelSerializer):
    class Meta:
        model = TDS
        fields = '__all__'