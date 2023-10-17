from rest_framework import serializers

from salescustomer.models.Dc_model import DC
from .Dc_item_serializers import DcItemSerializer

class DCSerializer(serializers.ModelSerializer):
    class Meta:
        model = DC
        fields = '__all__'
        depth=1
        
        
        
class ShortDeliveryChallanSerializer(serializers.ModelSerializer):
    class Meta:
        model = DC
        fields = ['dc_id', 'total', 'dc_date', 'dc_ref_no', 'dc_serial', 'customer_id', 'dc_status', 'company_id',
                  'branch_id']
        depth = 1
        
class dcshortbycompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = DC
        fields = ['is_converted', 'total', 'dc_date', 'dc_ref_no', 'dc_serial', 'customer_id', 'dc_status', 'dc_id',
                  ]
        depth = 1


class JoinDcItemSerializer(serializers.ModelSerializer):
    dc_items = DcItemSerializer(many=True)

    class Meta:
        model = DC
        fields = '__all__'
        depth = 1



class UpdtDcItemSerializer(serializers.ModelSerializer):
    dc_items = DcItemSerializer(many=True)

    class Meta:
        model = DC
        fields = '__all__'
        
        
class DeliveryChalanSerializerUpdate(serializers.ModelSerializer):
    class Meta:
        model = DC
        fields = '__all__'