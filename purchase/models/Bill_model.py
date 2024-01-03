from django.db import models
from company.models import Company, Branch,Company_Year
from item.models.item_model import Item
# from .models import *  # Invoice, SO, Estimate
from django.utils.timezone import now
import uuid

from salescustomer.BaseModel import BaseDateid,BaseTaxAmount,BaseTaxTotal

from .Vendor_model import Vendor
from .Tds_model import TDS
class Bill(BaseDateid,BaseTaxTotal,BaseTaxAmount):
    bill_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    vendor_id = models.ForeignKey(Vendor, on_delete=models.SET_NULL, null=True, related_name='vendor_bills')
    # customer_id = models.ForeignKey("salescustomer.SalesCustomer", on_delete=models.SET_NULL, null=True)
    is_bill_generate = models.BooleanField(default=False)
    bill_status = models.CharField(max_length=50, blank=True, default='null', null=True)
    payment_status = models.CharField(max_length=50, blank=True, default='null', null=True)
    company_id = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True, related_name='Company_bills')
    company_yearid = models.ForeignKey(Company_Year, on_delete=models.SET_NULL, null=True)
    branch_id = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True)
    bill_serial = models.CharField(max_length=50, blank=True, default='null', null=True)
    bill_ref_no = models.CharField(max_length=50, blank=True, default='null', null=True)
    order_no = models.CharField(max_length=50, blank=True, default='null', null=True)
    bill_date = models.DateField(blank=True, null=True)
    due_date = models.DateField(blank=True, null=True)
    discount_type = models.CharField(max_length=50, blank=True, default='null', null=True)
    tax_Type = models.CharField(max_length=50, blank=True, default='null', null=True)
    amount_due = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    supply_place = models.CharField(max_length=50, blank=True, default='null', null=True)
    # ayment_mode=models.CharField(max_length=50, blank=True, default='null', null=True)
    sub_total = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    total = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    cess_total = models.DecimalField(default=0.00, decimal_places=2, max_digits=15)
    charges = models.ManyToManyField('transaction.ChargeTransaction', related_name='bill_charges_transaction', blank=True)
    total_charges = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    total_gst = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    tcs_id = models.ForeignKey("salescustomer.TCS", on_delete=models.SET_NULL, null=True)
    tds_id = models.ForeignKey(TDS, on_delete=models.SET_NULL, null=True)
    notes = models.CharField(max_length=50, blank=True, default='null', null=True)
    tcs_amount = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    tds_amount = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    total_quantity = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    entered_discount = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    discount_account = models.CharField(max_length=50, blank=True, default='null', null=True)
    discount = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    terms_condition = models.CharField(max_length=50, blank=True, default='null', null=True)
    term_name = models.CharField(max_length=50, blank=True, default='null', null=True)
    no_of_days = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    shipping_charges = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    packing_charges = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    adjustment = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    select_tax = models.CharField(max_length=50, blank=True, default='null', null=True)
    attach_file = models.FileField(max_length=250, blank=True, default='null', null=True)
    OpenAmount = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    AmountIncludesVAT = models.CharField(max_length=50, blank=True, default='null', null=True)
    convt_type = models.CharField(max_length=50, blank=True, default='null', null=True)
    convt_id = models.CharField(max_length=50, blank=True, default='null', null=True)
    convt_serial = models.CharField(max_length=50, blank=True, default='null', null=True)
    convt_ref_no = models.CharField(max_length=50, blank=True, default='null', null=True)
    is_converted = models.BooleanField(default=False)
    TermsRefFullName = models.CharField(max_length=50, blank=True, default='null', null=True)
    TermsRefListID = models.CharField(max_length=50, blank=True, default='null', null=True)
    From_convt_type = models.CharField(max_length=50, blank=True, default='null', null=True)
    From_convt_id = models.CharField(max_length=50, blank=True, default='null', null=True)
    From_convt_serial = models.CharField(max_length=50, blank=True, default='null', null=True)
    From_convt_ref_no = models.CharField(max_length=50, blank=True, default='null', null=True)
    From_is_converted = models.BooleanField(default=False)
    To_convt_type = models.CharField(max_length=50, blank=True, default='null', null=True)
    To_convt_id = models.CharField(max_length=50, blank=True, default='null', null=True)
    To_convt_serial = models.CharField(max_length=50, blank=True, default='null', null=True)
    To_convt_ref_no = models.CharField(max_length=50, blank=True, default='null', null=True)
    To_is_converted = models.BooleanField(default=False)
    class Meta:
        verbose_name_plural = 'Bills'
        ordering = ['-created_date']

    def __str__(self):
        return self.bill_serial
