
from django.db import models
from company.models import Company, Branch,Company_Year
# from salescustomercustomer.models import salescustomerCustomer
from django.utils.timezone import now
import uuid
from salescustomer.BaseModel import BaseDateid

from item.models.item_model import Item
from django.db.models import Sum

class Stock(BaseDateid):
    st_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    company_id = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True)
    company_yearid = models.ForeignKey(Company_Year, on_delete=models.SET_NULL, null=True)
    branch_id = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True)
    item_id =models.CharField(max_length=50, default='null', blank=True, null=True)
    item_name =models.CharField(max_length=50, default='null', blank=True, null=True)
    ref_id =models.CharField(max_length=50, default='null', blank=True, null=True)
    ref_tblname =models.CharField(max_length=50, default='null', blank=True, null=True)
    stock_in=models.IntegerField(default=0)
    stock_out=models.IntegerField(default=0)
    quantity=models.IntegerField(default=0)
    module=models.CharField(max_length=50, default='null', blank=True, null=True)
    formname=models.CharField(max_length=50, default='null', blank=True, null=True)
    stage= models.CharField(max_length=50, default='null', blank=True, null=True)
    date = models.DateField(blank=True, null=True)
    warehouse_id=models.CharField(max_length=50, default='null', blank=True, null=True)
    #stock_on_hand=models.IntegerField(default=0)
    adjusted_qty=models.IntegerField(default=0)
    changed_value= models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    amount= models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    rate= models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    adjusted_value= models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    current_value= models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    class Meta:
        verbose_name_plural = 'Stock'
        ordering =['-created_date']

    def __str__(self):
        return self.item_name if self.item_name else self.item_id
    
def getstock_on_hand(item_id):
    sum_stok_in=Stock.objects.filter(item_id=item_id).aggregate(Sum('stock_in'))
    sum_stok_out=Stock.objects.filter(item_id=item_id).aggregate(Sum('stock_out'))
    if not sum_stok_in['stock_in__sum'] and not sum_stok_out['stock_out__sum']:
        return 0
    stock_on_hand= sum_stok_in['stock_in__sum'] - sum_stok_out['stock_out__sum']
    return stock_on_hand
