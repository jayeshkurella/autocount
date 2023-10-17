from django.db import models
from company.models import Company, Branch,Company_Year
from item.models.item_model import Item
# from .models import *  # Invoice, SO, Estimate
from django.utils.timezone import now
import uuid
from salescustomer.BaseModel import BaseDateid,BaseTaxAmount,BaseTaxTotal






class DebitItem(BaseDateid,BaseTaxAmount,BaseTaxTotal):  # BaseTaxAmount
    dnitem_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    dn_id = models.ForeignKey("purchase.DebitNote", on_delete=models.SET_NULL, null=True,
                              related_name='debit_note_items')
    item_id = models.ForeignKey(Item, on_delete=models.SET_NULL, null=True)
    coa_id = models.ForeignKey("coa.COA", on_delete=models.SET_NULL, null=True)
    item_name = models.CharField(max_length=50, blank=True, default='null', null=True)
    quantity = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    rate = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    tax_rate = models.PositiveIntegerField(default=0, blank=True, null=True)
    tax_name = models.CharField(max_length=50, blank=True, default='null', null=True)
    tax_type = models.CharField(max_length=50, blank=True, default='null', null=True)
    taxamount = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    amount = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    customer_id = models.ForeignKey("salescustomer.SalesCustomer", on_delete=models.SET_NULL, null=True)
    company_id = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True)
    company_yearid = models.ForeignKey(Company_Year, on_delete=models.SET_NULL, null=True)
    branch_id = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True)
    vendor_id = models.ForeignKey("purchase.Vendor", on_delete=models.SET_NULL, null=True)

    class Meta:
        verbose_name_plural = 'debit item'
