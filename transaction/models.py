from django.db import models
import uuid
from django.db.models.signals import post_save
from django.dispatch import receiver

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
        ordering = ['-created_date']

    def __str__(self):
        return f'{self.from_acc_name}=>{self.to_acc_name}'


class Ledger(BaseDateid):
    ledger_id = models.AutoField(primary_key=True)
    account = models.CharField(max_length=150, blank=True, default='null', null=True)
    acc_type = models.CharField(max_length=150, blank=True, default='null', null=True)
    acc_head = models.CharField(max_length=150, blank=True, default='null', null=True)
    acc_subhead = models.CharField(max_length=150, blank=True, default='null', null=True)
    acc_name = models.CharField(max_length=150, blank=True, default='null', null=True)
    transaction = models.ForeignKey(MasterTransaction,null=True, blank=True, on_delete=models.CASCADE,
                                related_name='transaction_ledgers')
    trans_date = models.DateField(blank=True, null=True)
    debit = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    credit = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    balance = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    reference = models.CharField(max_length=255, blank=True)
    company = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f'{self.acc_name}'
# #
@receiver(post_save,sender=MasterTransaction)
def reduce_from_account(sender, instance,created,*args,**kwargs):
    if created:
        if instance.from_acc_type in ["Assets","Income","Expenses"]:
            Ledger.objects.create(
                account=instance.from_account,
                acc_type=instance.from_acc_type,
                acc_head=instance.from_acc_head,
                acc_subhead=instance.from_acc_subhead,
                acc_name=instance.from_acc_name,
                transaction=instance,
                debit=instance.debit,

                company=instance.company_id,
                trans_date=instance.trans_date
            )
        else:
            Ledger.objects.create(
                account=instance.from_account,
                acc_type=instance.from_acc_type,
                acc_head=instance.from_acc_head,
                acc_subhead=instance.from_acc_subhead,
                acc_name=instance.from_acc_name,
                transaction=instance,
                credit=instance.credit,
                company = instance.company_id,
                trans_date=instance.trans_date
            )

        if instance.to_acc_type in ["Assets","Income","Expenses"]:
            print(f"{instance.to_acc_type} => for debit {instance.to_acc_name}")
            Ledger.objects.create(
                account=instance.to_account,
                acc_type=instance.to_acc_type,
                acc_head=instance.to_acc_head,
                acc_subhead=instance.to_acc_subhead,
                acc_name=instance.to_acc_name,
                transaction=instance,
                credit=instance.credit,
                company=instance.company_id,
                trans_date=instance.trans_date
            )
        else:
            print(f"{instance.to_acc_type} => for credit")
            Ledger.objects.create(
                account=instance.to_account,
                acc_type=instance.to_acc_type,
                acc_head=instance.to_acc_head,
                acc_subhead=instance.to_acc_subhead,
                acc_name=instance.to_acc_name,
                transaction=instance,
                debit=instance.debit,
                company=instance.company_id,
                trans_date=instance.trans_date
            )
