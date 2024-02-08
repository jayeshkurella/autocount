from rest_framework import serializers
from purchase.models.Bill_Item_model import Bill_Item
from item.models.stock_model import getstock_on_hand
class BillItemSerializer(serializers.ModelSerializer):    
    class Meta:
        model = Bill_Item
        fields = '__all__'
        
        
class BillItemSerializer(serializers.ModelSerializer):    
    class Meta:
        model = Bill_Item        
        fields = ['bill_id','billitem_id','vendor_id','customer_id',
                  'cess_rate','cess_amount',
                  'item_name','item_id','amount','discount','quantity','rate',
                  'taxamount','tax_name','sgst_amount','cgst_amount','igst_amount','coa_id']
        depth=1

class BillItemSerializerGet(serializers.ModelSerializer):
    class Meta:
        model = Bill_Item
        fields = ['bill_id','billitem_id','vendor_id','customer_id',
                  'cess_rate','cess_amount',
                  'item_name','item_id','amount','discount','quantity','rate',
                  'taxamount','tax_name','sgst_amount','cgst_amount','igst_amount','coa_id']

    def to_representation(self, instance):
        # Customize the representation of the serialized data
        representation = super().to_representation(instance)

        representation['stock_quantity'] = getstock_on_hand(instance.item_id.item_id)
        return representation
        
class GSTReportsBillItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bill_Item
        fields = '__all__'
        depth=2
        
        
class GETBillItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bill_Item
        fields = '__all__'