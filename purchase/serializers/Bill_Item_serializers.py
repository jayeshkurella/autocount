from rest_framework import serializers
from purchase.models.Bill_Item_model import Bill_Item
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
        
        
class GSTReportsBillItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bill_Item
        fields = '__all__'
        depth=2
        
        
class GETBillItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bill_Item
        fields = '__all__'