from rest_framework import serializers
from item.models.adjustment_item_model import AdjustmentItem


#Adjustment Item means item Quntity an And Value Adjust mented are used Item Adjustment Section
class AdjustmentItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdjustmentItem
        fields = '__all__'
        depth=1
