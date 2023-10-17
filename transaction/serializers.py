from rest_framework import serializers

from .models import MasterTransaction

class MasterTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = MasterTransaction
        fields = '__all__'