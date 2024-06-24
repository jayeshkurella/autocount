from rest_framework import serializers
from salescustomer.models.Invoice_model import Invoice
from .Invoice_item_serializers import InvoiceItemSerializer,reports2AInvoiceItemSerializer


class CustomerInvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Invoice
        fields = '__all__'
        
        
        
class InvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Invoice
        exclude = ('attach_file', )
        depth=1
        
        
class GST2AreportsInvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Invoice
        fields='__all__'
        depth=1
        
        
class ShortInvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Invoice
        fields = ['invoice_id', 'invoice_date', 'order_no', 'amount_due', 'due_date', 'invoice_serial', 'customer_id',
                  'invoice_status', 'amount', 'total', 'company_id', 'branch_id']
        depth = 1



class invoiceshortbycompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Invoice
        fields = ['invoice_id', 'invoice_date', 'order_no', 'amount_due', 'due_date', 'invoice_serial', 'customer_id',
                  'invoice_status', 'payment_status', 'amount', 'total','amount_due','is_converted','invoice_ref_no','retail_invoice',
                  'charges']
        depth = 1
        
        
class JoinInvoiceAndInvoiceItemSerializer(serializers.ModelSerializer):
    invoice_items = InvoiceItemSerializer(many=True)

    class Meta:
        model = Invoice
        fields = '__all__'
        depth = 1
    def to_representation(self,instance):
        representation = super().to_representation(instance)

        representation['pr_ids'] = [i.pr_id for i in  instance.invoice_prs.all()]
        return representation


class InvoiceAndInvoiceItem2ASerializer(serializers.ModelSerializer):
    invoice_items = reports2AInvoiceItemSerializer(many=True)

    class Meta:
        model = Invoice
        fields = '__all__'
        depth = 1        
        
class GSTReportsONLYInvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Invoice
        fields = '__all__'
        depth=2
        