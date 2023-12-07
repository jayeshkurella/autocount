from rest_framework import serializers

from salescustomer.models.Pr_model import PR



class PRMSerializer(serializers.ModelSerializer):
    class Meta:
        model = PR
        fields = '__all__'
        depth = 2



class PrShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = PR
        fields = ['pr_id', 'payment_serial', 'amount_excess', 'payment_ref_no', 'invoice_serial', 'invoice_amount',
                  'balance_amount', 'payment_date', 'payment_mode', 'amount_received', 'customer_id', 'company_id',
                  'branch_id']
        depth = 1
        
        
        
class prshortbycompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = PR
        fields = ['pr_id', 'payment_serial', 'amount_excess', 'payment_ref_no', 'invoice_serial', 'invoice_amount',
                  'balance_amount', 'payment_date', 'payment_mode', 'amount_received', 'customer_id', 'company_id',
                  'branch_id']
        depth = 1
        
        
        
        
class updtPRMSerializer(serializers.ModelSerializer):
    class Meta:
        model = PR
        fields = '__all__'
 
 
#Payment Recived Serializer
class PRSerializer(serializers.ModelSerializer):
    class Meta:
        model=PR
        fields=['invoice_id','payment_serial','amount_received','balance_amount','pr_id','amount_due','amount_excess','customer_id']
        depth=1
        

class GetPRshortbycompany_IDSerializer(serializers.ModelSerializer):
    class Meta:
        model = PR
        fields = ['pr_id', 'payment_serial', 'amount_excess', 'payment_ref_no', 'invoice_serial', 'invoice_amount',
                  'balance_amount', 'payment_date', 'payment_mode', 'amount_received', 'customer_id','is_converted'
                ]
        depth=1
        
           