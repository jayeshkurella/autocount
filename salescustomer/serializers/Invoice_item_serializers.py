from rest_framework import serializers

from salescustomer.models.Invoice_item_model import InvoiceItem

        
        
class InvoiceItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvoiceItem
        fields = '__all__'
        depth=1

        
class InvoiceItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvoiceItem
        fields = ['invoice_id',
                  'cess_rate', 'cess_amount',
                  'invoiceitem_id', 'item_name', 'amount', 'quantity', 'rate', 'tax', 'taxamount',
                  'tax_name', 'sgst_amount', 'cgst_amount', 'igst_amount','item_id','coa_id','discount']

    def to_representation(self,instance):
        representation = super().to_representation(instance)
        representation['hsn_sac'] = instance.item_id.hsn_code
        return representation
        
class reports2AInvoiceItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvoiceItem
        fields = '__all__'
        depth=1
        
        
        
class GSTReportsInvoiceItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvoiceItem
        fields = '__all__'
        depth=3