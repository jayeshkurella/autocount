from rest_framework import serializers
from purchase .models import Bill
from .Bill_Item_serializers import BillItemSerializer,BillItemSerializerGet
class BillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bill
        exclude = ('attach_file', )


class BillSerializer1(serializers.ModelSerializer):
    class Meta:
        model = Bill
        fields = ['bill_id','bill_status','payment_status','total','due_date','amount_due']  
        
class VendorBillSerializer(serializers.ModelSerializer):     
    class Meta:   
        model = Bill
        fields= '__all__'  
        
        
class billshortbycompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Bill
        fields = ['bill_id','vendor_id','bill_date','order_no','bill_serial',
                  'payment_status','bill_status','total','due_date','amount_due','company_id','branch_id', 'charges']
        depth=1
        
        
class billbyvendorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bill
        fields = ['bill_id','bill_serial','vendor_id','company_id','branch_id','total']  
        
        
class JoinBillAndBillItemSerializer(serializers.ModelSerializer):
    bill_items = BillItemSerializerGet(many=True)
    class Meta:
        model = Bill
        fields = '__all__'
        depth=1

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation['pm_ids'] = [i.pm_id for i in instance.bill_paymentmade.all()]
        return representation
        
class VendorBillSerializer(serializers.ModelSerializer):     
    class Meta:   
        model = Bill
        fields= '__all__'
        
        
class GSTReportsONLYBillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bill
        fields = '__all__'
        depth=2
        
        
class ForPaginationJoinBillAndBillItemSerializer(serializers.ModelSerializer):
    bill_items = BillItemSerializer(many=True)
    class Meta:
        model = Bill
        fields = ['is_converted','bill_date', 'bill_serial', 'bill_ref_no', 'payment_status', 'vendor_id', 
                  'total', 'order_no',  'due_date', 'total', 'amount_due', 'bill_id','bill_items']
        depth=1