from banking.models.vendor_advanced_model import VendorAdvanced
from rest_framework import serializers

class VendorAdvancedSerializer(serializers.ModelSerializer):
    class Meta:
        model=VendorAdvanced
        fields='__all__'
        depth=1



class VendorPaymentGETSerializer(serializers.ModelSerializer):
    class Meta:
        model=VendorAdvanced
        fields= "__all__"



        
class UpdateVendorAdvanceSerializer(serializers.ModelSerializer):
    class Meta:
        model=VendorAdvanced
        fields='__all__'
        
class ForPaginationVendorAdvancedSerializer(serializers.ModelSerializer):
    class Meta:
        model=VendorAdvanced
        fields=['balance_amount', 'is_converted', 'paid_via', 'payment_serial', 'va_id', 'vendor_advance_date',
                'vendor_advance_ref_no', 'vendor_id', 'amount']
        depth=1