from rest_framework import serializers
from salescustomer.models.Creditnote_model import CreditNote
from .Credit_item_serializers import CreditNoteItemSerializer

class CreditNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = CreditNote
        fields = '__all__'
        
class ShortCreditNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = CreditNote
        fields = ['cn_id', 'total', 'cn_date', 'cn_ref_no', 'customer_id', 'cn_status', 
                  'is_converted','balance_amount','cn_serial']
        depth = 1
       
     
        
        
class JoinCreditNoteItemSerializer(serializers.ModelSerializer):
    credit_note_items = CreditNoteItemSerializer(many=True)

    class Meta:
        model = CreditNote
        fields = '__all__'
        depth = 1





class GSTReportONLYCnSerializer(serializers.ModelSerializer):
    class Meta:
        model = CreditNote
        fields = '__all__'
        depth=2
        
        
        
class CreditNoteonlyserializer(serializers.ModelSerializer):
    class Meta:
        model = CreditNote
        fields ='__all__'
        
        
class CreditNoteStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model=CreditNote
        fields=['cn_status']