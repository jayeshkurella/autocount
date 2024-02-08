from rest_framework import serializers
from salescustomer.models.Creditnote_model import CreditNote
from .Credit_item_serializers import CreditNoteItemSerializerGet

class CreditNoteSerializer(serializers.ModelSerializer):

    class Meta:
        model = CreditNote
        exclude = ['attach_file', ]
        
class ShortCreditNoteSerializer(serializers.ModelSerializer):
    cn_date = serializers.DateTimeField(read_only=True, format="%Y-%m-%d")
    class Meta:
        model = CreditNote
        fields = ['cn_id', 'total', 'cn_date', 'cn_ref_no', 'customer_id', 'cn_status', 
                  'is_converted','balance_amount','cn_serial']
        depth = 1
       
     
        
        
class JoinCreditNoteItemSerializer(serializers.ModelSerializer):
    cn_date = serializers.DateTimeField(read_only=True, format="%Y-%m-%d")
    credit_note_items = CreditNoteItemSerializerGet(many=True)

    class Meta:
        model = CreditNote
        fields = '__all__'
        depth = 1

    def to_representation(self, instance):
        # Customize the representation of the serialized data
        representation = super().to_representation(instance)


        return representation





class GSTReportONLYCnSerializer(serializers.ModelSerializer):
    cn_date = serializers.DateTimeField(read_only=True, format="%Y-%m-%d")
    class Meta:
        model = CreditNote
        fields = '__all__'
        depth=2
        
        
        
class CreditNoteonlyserializer(serializers.ModelSerializer):
    cn_date = serializers.DateTimeField(read_only=True, format="%Y-%m-%d")
    class Meta:
        model = CreditNote
        fields ='__all__'
        
        
class CreditNoteStatusSerializer(serializers.ModelSerializer):
    cn_date = serializers.DateTimeField(read_only=True, format="%Y-%m-%d")
    class Meta:
        model=CreditNote
        fields=['cn_status']