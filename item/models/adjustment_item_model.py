from django.db import models
from company.models import Company, Branch,Company_Year
# from salescustomercustomer.models import salescustomerCustomer
from django.utils.timezone import now
import uuid
from salescustomer.BaseModel import BaseDateid

from item.models.adjustment_model import Adjustment





class AdjustmentItem(BaseDateid):
    adjitem_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    coa_id= models.ForeignKey("coa.COA", on_delete=models.SET_NULL, null=True)
    adj_id= models.ForeignKey(Adjustment, on_delete=models.SET_NULL, null=True, related_name='adj_items')
    company_id = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True)
    warehouse_id=models.CharField(max_length=50, default='null', blank=True, null=True)
    company_yearid = models.ForeignKey(Company_Year, on_delete=models.SET_NULL, null=True)
    adjusted_qty=models.IntegerField(default=0,null=True)
    changed_value= models.IntegerField(default=0,null=True)
    amount= models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    rate= models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    adjusted_value= models.IntegerField(default=0,null=True)
    current_value= models.IntegerField(default=0,null=True)
    item_id =models.CharField(max_length=50, default='null', blank=True, null=True)
    item_name =models.CharField(max_length=50, default='null', blank=True, null=True)