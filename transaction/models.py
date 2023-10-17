from django.db import models
import uuid

from salescustomer.models.Salescustomer_model import SalesCustomer
from salescustomer.BaseModel import BaseDateid
from company.models import Company,Branch

#Commented By SK
# Master Transaction 
# All the Transaction Of Banking Sales And Purchase 
class MasterTransaction(BaseDateid):
    mast_id=models.UUIDField(primary_key=True, default = uuid.uuid4)
    L1detail_id=models.CharField(max_length=150, blank=True, default='null', null=True)
    L1detailstbl_name= models.CharField(max_length=150, blank=True, default='null', null=True)
    debit = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True,default=0.00)
    credit =models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True,default=0.00)     
    L2detail_id= models.CharField(max_length=150, blank=True, default='null', null=True)
    L2detailstbl_name= models.CharField(max_length=150, blank=True, default='null', null=True)
    L3detail_id= models.CharField(max_length=150, blank=True, default='null', null=True)
    L3detailstbl_name= models.CharField(max_length=150, blank=True, default='null', null=True)
    main_module= models.CharField(max_length=150, blank=True, default='null', null=True)
    module= models.CharField(max_length=150, blank=True, default='null', null=True)
    sub_module= models.CharField(max_length=150, blank=True, default='null', null=True)
    transc_deatils= models.CharField(max_length=150, blank=True, default='null', null=True)
    banking_module_type= models.CharField(max_length=150, blank=True, default='null', null=True)
    journal_module_type= models.CharField(max_length=150, blank=True, default='null', null=True)
    trans_date=models.DateField(blank=True,null=True)
    trans_status= models.CharField(max_length=150, blank=True, default='null', null=True)
    to_account= models.CharField(max_length=150, blank=True, default='null', null=True)
    to_acc_type= models.CharField(max_length=150, blank=True, default='null', null=True)
    to_acc_head= models.CharField(max_length=150, blank=True, default='null', null=True)
    to_acc_subhead= models.CharField(max_length=150, blank=True, default='null', null=True)
    to_acc_name= models.CharField(max_length=150, blank=True, default='null', null=True)
    from_account= models.CharField(max_length=150, blank=True, default='null', null=True)
    from_acc_type= models.CharField(max_length=150, blank=True, default='null', null=True)
    from_acc_head= models.CharField(max_length=150, blank=True, default='null', null=True)
    from_acc_subhead= models.CharField(max_length=150, blank=True, default='null', null=True)
    from_acc_name= models.CharField(max_length=150, blank=True, default='null', null=True)
    customer_id=models.ForeignKey(SalesCustomer, on_delete=models.SET_NULL, null=True)
    vendor_id = models.ForeignKey("purchase.Vendor", on_delete=models.SET_NULL, null=True)
    is_customer= models.CharField(max_length=150, blank=True, default='null', null=True)
    comp_yearid= models.CharField(max_length=150, blank=True, default='null', null=True)
    company_id=models.ForeignKey(Company,on_delete=models.SET_NULL,null=True)
    branch_id=models.ForeignKey(Branch,on_delete=models.SET_NULL,null=True)
    attach_file = models.FileField(default='null', blank=True, null=True)  
    class Meta:
        verbose_name_plural = 'Master_Transaction'     
    # def __str__(self):
    #     return str (self.mast_id)