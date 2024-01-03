from rest_framework import serializers

from .models import MasterTransaction,Charges,ChargeTransaction

class MasterTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = MasterTransaction
        fields = '__all__'

class ChargesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Charges
        fields = '__all__'

    def to_representation(self, instance):
        # Customize the representation of the serialized data
        representation = super().to_representation(instance)

        representation['label'] = instance.charge_name
        representation['value'] = instance.chg_id
        return representation



class ChargeTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChargeTransaction
        fields = '__all__'