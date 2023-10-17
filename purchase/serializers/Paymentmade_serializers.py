from rest_framework import serializers
from purchase.models.Paymentmade_model import PaymentMade



class PaymentmadeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentMade
        fields= '__all__'	
        
        
        
class paymentmadeshortbycompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentMade
        fields=['pm_id','payment_ref_no','paid_through','amount_payable','bill_serial','balance_amount','vendor_id','company_id','bill_date','bill_amount','payment_date','payment_ref_no','payment_mode','amount_payable','amount_due','payment_serial']
        depth=1
        
class UpdtPaymentmadeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentMade
        fields= '__all__'	
        
        
        
class VendorPaymentMadeSerializer(serializers.ModelSerializer):
    class Meta:
        model=PaymentMade
        fields= ['pm_id','payment_serial','amount_payable','balance_amount','amount_due','amount_excess']
        
class ForPaginationpaymentmadeshortbycompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentMade
        fields=['pm_id','payment_ref_no','paid_through','amount_payable','bill_serial','balance_amount',
                'vendor_id','bill_date','bill_amount','payment_date','payment_ref_no','payment_mode','amount_payable','amount_due','payment_serial',
                'is_converted', 'amount_excess']
        depth=1
