from django.db import models
from company.models import Company, Branch,Company_Year
# from salescustomercustomer.models import salescustomerCustomer
from django.utils.timezone import now
import uuid
from salescustomer.BaseModel import BaseDateid
from purchase.models.Vendor_model import Vendor
from salescustomer.models.Salescustomer_model import SalesCustomer
from coa.models import COA
from item.models.tax_name_model import TaxName

class Item(BaseDateid):
    item_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    company_id = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True, related_name='company_items')
    company_yearid = models.ForeignKey(Company_Year, on_delete=models.SET_NULL, null=True)
    branch_id = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True)
    est_id = models.ForeignKey(SalesCustomer, on_delete=models.SET_NULL, null=True, related_name='item_data')
    vendor_id = models.ForeignKey(Vendor, on_delete=models.SET_NULL, null=True)
    coa_id = models.ForeignKey(COA, on_delete=models.SET_NULL, null=True)
    tax_id = models.ForeignKey(TaxName, on_delete=models.SET_NULL, null=True)
    ref_no = models.CharField(max_length=50, default='null', blank=True, null=True)
    # user_id = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    # role_id = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True)
    item_category = models.CharField(max_length=50, blank=True, null=True)
    name = models.CharField(max_length=100, default='null', blank=True, null=True)
    sku = models.CharField(max_length=50, default='null', blank=True, null=True)
    sac = models.CharField(max_length=50, default='null', blank=True, null=True)
    hsn_code = models.CharField(max_length=50, default='null', blank=True, null=True)
    unit = models.CharField(max_length=50, default='null', blank=True, null=True)
    category = models.CharField(max_length=50, default='null', blank=True, null=True)
    tax_preference = models.CharField(max_length=50, default='null', blank=True, null=True)
    item_description = models.CharField(max_length=50, default='null', blank=True, null=True)
    sale_price = models.DecimalField(decimal_places=2, default=0, max_digits=10, blank=True, null=True)
    sales_account = models.CharField(max_length=50, default='null', blank=True, null=True)
    sale_description = models.TextField(max_length=50, default='null', blank=True, null=True)
    cost_price = models.DecimalField(decimal_places=2, default=0, max_digits=10, blank=True, null=True)
    purchase_account = models.CharField(max_length=50, default='null', blank=True, null=True)
    purchase_description = models.TextField(max_length=50, default='null', blank=True, null=True)
    inventory_account = models.CharField(max_length=50, default='null', blank=True, null=True)
    inter_rate = models.CharField(max_length=50, blank=True, null=True)
    intra_rate = models.CharField(max_length=50, blank=True, null=True)
    opening_stock = models.DecimalField(decimal_places=2, default=0, max_digits=10, blank=True, null=True)
    opening_stock_rate = models.DecimalField(decimal_places=2, default=0, max_digits=10, blank=True, null=True)
    discount = models.DecimalField(decimal_places=2, default=0, max_digits=10, blank=True, null=True)
    reorder_point = models.DecimalField(decimal_places=2, default=0, max_digits=10, blank=True, null=True)
    preferred_vendor = models.CharField(max_length=50, blank=True, null=True)
    date = models.DateField(blank=True, null=True)
    exemption_reason = models.CharField(max_length=100, blank=True, null=True)
    track_inventory= models.BooleanField(blank=True, null=True)
    total= models.DecimalField(decimal_places=2, default=0, max_digits=10, blank=True, null=True)

    def __str__(self):
        return self.name
    class Meta:
        # db_table = "item"
        verbose_name_plural = 'Item'



