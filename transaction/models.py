from django.db import models
import uuid
from django.db.models.signals import post_save
from django.dispatch import receiver
from coa.models import COA
from salescustomer.models.Salescustomer_model import SalesCustomer
from salescustomer.models.Invoice_model import Invoice
from salescustomer.BaseModel import BaseDateid
from company.models import Company,Branch,Company_Year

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



rate_per_choices = [
    ('rate', 'rate'),
    ('percentage', 'percentage'),

]

amt_qty_choices = [
    ('total', 'total'),
    ('custom', 'custom'),

]

class Charges(BaseDateid):
    chg_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    company_id = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True)
    company_yearid = models.ForeignKey(Company_Year, on_delete=models.SET_NULL, null=True)
    branch_id = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True)
    charge_name = models.CharField(max_length=50, blank=True, null=True)
    amt_qty = models.CharField(max_length=50, blank=True, null=True,choices=amt_qty_choices)
    rate_per = models.CharField(max_length=50, blank=True, null=True,choices=rate_per_choices)
    rate = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    percentage = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)

    class Meta:
        ordering =['-created_date']

    def __str__(self):
        return self.charge_name

class ChargeTransaction(BaseDateid):
    chg_transaction_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    chg_id = models.ForeignKey(Charges, on_delete=models.SET_NULL, null=True,related_name='charges_transaction')
    bill_id = models.ForeignKey("purchase.Bill", on_delete=models.SET_NULL, null=True)
    invoice_id = models.ForeignKey("salescustomer.Invoice", on_delete=models.SET_NULL, null=True)
    total_amt = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    amt = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)

    def __str__(self):
        if self.invoice_id:
            return "Invoice"
        else:
            return "Bill"

@receiver(post_save, sender=ChargeTransaction)
def create_transaction(sender, instance=None, created=False, **kwargs):
    """
    A signal handler that creates a Token when a new User is created.
    """
    if created:
        company_id = instance.chg_id.company_id
        if instance.invoice_id:
            if instance.invoice_id.payment_status == "paid":
                account_receivable = COA.objects.get(company_id=company_id, account_name="Sales to Customer(Cash)")
            else:
                account_receivable = COA.objects.get(company_id=company_id, account_subhead="Account Receivables")
            TO_COA = COA.objects.get(company_id=company_id, account_name="Output Charges")
            MasterTransaction.objects.create(
                L1detail_id=instance.invoice_id.invoice_id,
                L1detailstbl_name='Invoice',
                main_module='Sales',
                module='Invoice',
                sub_module='Invoice',
                transc_deatils='Invoice',
                banking_module_type='Invoice',
                journal_module_type='Invoice',
                trans_date=instance.invoice_id.invoice_date,
                trans_status='Manually Added',
                debit=instance.total_amt,
                to_account=account_receivable.coa_id,
                to_acc_type=account_receivable.account_type,
                to_acc_head=account_receivable.account_head,
                to_acc_subhead=account_receivable.account_subhead,
                to_acc_name=account_receivable.account_name,
                credit=instance.total_amt,
                from_account=TO_COA.coa_id,
                from_acc_type=TO_COA.account_type,
                from_acc_head=TO_COA.account_head,
                from_acc_subhead=TO_COA.account_subhead,
                from_acc_name=TO_COA.account_name,
                company_id=company_id,
                customer_id=instance.invoice_id.customer_id)

        if instance.bill_id:
            account_payable = COA.objects.get(company_id=company_id, account_subhead='Account Payables')
            TO_COA = COA.objects.get(company_id=company_id, account_name="Input Charges")
            MasterTransaction.objects.create(
                L1detail_id=instance.bill_id.bill_id,
                L1detailstbl_name='Bill',
                main_module='Purchase',
                module='Bill',
                sub_module='Bill',
                transc_deatils='Bill',
                banking_module_type='Bill',
                journal_module_type='Bill',
                trans_date=instance.bill_id.bill_date,
                trans_status='Manually Added',
                debit=instance.total_amt,
                to_account=TO_COA.coa_id,
                to_acc_type=TO_COA.account_type,
                to_acc_head=TO_COA.account_head,
                to_acc_subhead=TO_COA.account_subhead,
                to_acc_name=TO_COA.account_name,
                credit=instance.total_amt,
                from_account=account_payable.coa_id,
                from_acc_type=account_payable.account_type,
                from_acc_head=account_payable.account_head,
                from_acc_subhead=account_payable.account_subhead,
                from_acc_name=account_payable.account_name,
                company_id=company_id,
                vendor_id=instance.bill_id.vendor_id)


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
