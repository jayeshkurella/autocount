from rest_framework import serializers
from purchase.models.DebitItem_model import DebitItem

class DebitNoteItemSerializer(serializers.ModelSerializer):    
    class Meta:
        model = DebitItem        
        fields = ['dn_id','coa_id','dnitem_id','item_name','item_id','amount','quantity','rate','tax_name','taxamount','cgst_amount','sgst_amount','igst_amount']
        depth=1

class DebitNoteItemSerializerGet(serializers.ModelSerializer):
    class Meta:
        model = DebitItem
        fields = ['dn_id','coa_id','dnitem_id','item_name','item_id','amount','quantity','rate','tax_name','taxamount','cgst_amount','sgst_amount','igst_amount']


class UpdatesDebitnoteItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = DebitItem
        fields = '__all__'
        
        

class GSTReportsDebitnoteItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = DebitItem
        fields = '__all__'
        depth=2