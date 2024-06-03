from django.db import models
from company.models import Company, Branch,Company_Year
from django.utils.timezone import now
import uuid
from salescustomer.BaseModel import *
from company.models import Company
from django.db.models.signals import post_save
from django.dispatch import receiver
# Create your models here.
class COA(BaseDateid):
    coa_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    account_type = models.CharField(max_length=50, blank=True, null=True)
    account_head = models.CharField(max_length=50, blank=True, null=True)
    account_subhead = models.CharField(max_length=50, blank=True, null=True)
    company_id = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True)
    company_yearid = models.ForeignKey(Company_Year, on_delete=models.SET_NULL, null=True)
    # ah_id = models.ForeignKey(coa.AccountHead, on_delete=models.SET_NULL, null=True)
    branch_id = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True)
    account_name = models.CharField(max_length=50, blank=True, null=True)
    account_code = models.CharField(max_length=50, blank=True, null=True)
    description = models.TextField(max_length=150, blank=True, null=True)
    add_to_watchlist_on_my_dashboard = models.BooleanField(blank=True, null=True)
    mark_this_is_sub_account = models.BooleanField(blank=True, null=True)
    is_child_allowed = models.BooleanField(blank=True, null=True)
    parent_account = models.CharField(max_length=50, blank=True, null=True)
    parent_id = models.CharField(max_length=50, blank=True, null=True, default='null')
    ListID = models.CharField(max_length=50, blank=True, null=True)
    EditSequence = models.CharField(max_length=50, blank=True, null=True)
    Name = models.CharField(max_length=50, blank=True, null=True)
    FullName = models.CharField(max_length=50, blank=True, null=True)
    IsActive = models.BooleanField(default=False, blank=True, null=True)
    ParentRefListID = models.CharField(max_length=50, blank=True, null=True)
    ParentRefFullName = models.CharField(max_length=50, blank=True, null=True)
    Sublevel = models.CharField(max_length=50, blank=True, null=True)
    SpecialAccountType = models.CharField(max_length=50, blank=True, null=True)
    IsTaxAccount = models.BooleanField(default=False, blank=True, null=True)
    AccountNumber = models.CharField(max_length=50, blank=True, null=True)
    BankNumber = models.CharField(max_length=50, blank=True, null=True)
    Balance = models.FloatField(default=0, blank=True, null=True)
    balance = models.FloatField(default=0, blank=True, null=True)
    open_balance = models.FloatField(default=0, blank=True, null=True)
    TotalBalance = models.FloatField(default=0, blank=True, null=True)
    OpenBalance = models.FloatField(default=0, blank=True, null=True)
    OpenBalanceDate = models.DateField(blank=True, null=True)
    SalesTaxCodeRefListID = models.CharField(max_length=50, blank=True, null=True)
    SalesTaxCodeRefFullName = models.CharField(max_length=50, blank=True, null=True)
    TaxCodeRefListID = models.CharField(max_length=50, blank=True, null=True)
    TaxCodeRefFullName = models.CharField(max_length=50, blank=True, null=True)
    TaxLineInfoRetTaxLineID = models.CharField(max_length=50, blank=True, null=True)
    TaxLineInfoRetTaxLineName = models.CharField(max_length=50, blank=True, null=True)
    CashFlowClassification = models.CharField(max_length=50, blank=True, null=True)
    CurrencyRefListID = models.CharField(max_length=50, blank=True, null=True)
    CurrencyRefFullName = models.CharField(max_length=50, blank=True, null=True)
    isdefault=models.BooleanField(default=False, blank=True, null=True)
    class Meta:
        db_table = "coa"
        verbose_name_plural = 'Chart Of Account'
        ordering = ['-created_date']

    def __str__(self):
        if self.account_name:
            return self.account_name
        return self.account_subhead

    @classmethod
    def get_account_paybles(cls, comp_id):
        account_payable = cls.objects.get(
            company_id=comp_id, account_subhead='Account Payables',isdefault=True)
        return account_payable
    @classmethod
    def get_inventory_assets(cls, comp_id):
        inven_assets = cls.objects.get(
            company_id=comp_id, account_subhead='Inventory Assets')
    @classmethod
    def get_account_recievables(cls, comp_id):
        account_recievables = cls.objects.get(
            company_id=comp_id, account_subhead='Account Receivables',isdefault=True)
        return account_recievables


class AccountHead(BaseDateid):
    ah_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    company_id = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True)
    company_yearid = models.ForeignKey(Company_Year, on_delete=models.SET_NULL, null=True)
    branch_id = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True)
    coa_id = models.ForeignKey(COA, on_delete=models.SET_NULL, null=True)
    account_type = models.CharField(max_length=50, blank=True, null=True)
    account_head = models.CharField(max_length=50, blank=True, null=True)
    account_subhead = models.CharField(max_length=50, blank=True, null=True)
    account_name = models.CharField(max_length=50, blank=True, null=True)
    type = models.CharField(max_length=50, blank=True, null=True)
    category = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        verbose_name_plural = 'Account Head'

    def __str__(self):
        return self.account_type


class OpeningBalance(BaseDateid):
    ob_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    coa_id = models.ForeignKey(COA, on_delete=models.SET_NULL, null=True, related_name='opbalance')
    available_balance = models.CharField(max_length=50, blank=True, null=True)
    opening_balance = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    closing_balance = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    credit = models.FloatField(blank=True, null=True)
    debit = models.FloatField(blank=True, null=True)
    migration_date = models.DateField(blank=True, null=True)
    company_id = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True)
    company_yearid = models.ForeignKey(Company_Year, on_delete=models.SET_NULL, null=True)
    branch_id = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True)
    notes = models.CharField(max_length=200, null=True)

    class Meta:
        verbose_name_plural = 'Opening Balance'
        ordering =["-created_date"]

    def __str__(self):
        return str(self.coa_id.account_name)

class TransactionDetail(models.Model):
    L1detail_id = models.CharField(max_length=100, blank=True, default='null', null=True)
    company_id = models.CharField(max_length=100, primary_key=True)
    account = models.CharField(max_length=100, blank=True, default='null', null=True)
    account_type = models.CharField(max_length=100, blank=True, default='null', null=True)
    account_head = models.CharField(max_length=100, blank=True, default='null', null=True)
    account_subhead = models.CharField(max_length=100, blank=True, default='null', null=True)
    account_name = models.CharField(max_length=100, blank=True, default='null', null=True)
    trans_date = models.DateField(blank=True,null=True)
    trans_status = models.CharField(max_length=100, blank=True, default='null', null=True)
    amount = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    amount_type = models.CharField(max_length=100, blank=True, default='null', null=True)

    class Meta:
        managed = False
        db_table = 'transaction_detail'

# Create your models here.
class BaseCOA(BaseDateid):
    account_type = models.CharField(max_length=50, blank=True, null=True)
    account_head = models.CharField(max_length=50, blank=True, null=True)
    account_subhead = models.CharField(max_length=50, blank=True, null=True)
    account_name = models.CharField(max_length=50, blank=True, null=True)
    class Meta:
        verbose_name_plural = 'BaseCOA'

    def __str__(self):
        if self.account_name:
            return self.account_name
        return self.account_subhead

#
# @receiver(post_save,sender=COA)
# def total_balance_update(sender, instance,created,*args,**kwargs):
#     instance.TotalBalance = instance.OpenBalance + instance.Balance
#     instance.save()

@receiver(post_save, sender=BaseCOA)
def base_coa_post_save(sender, instance, **kwargs):
    comp = Company.objects.all()
    print("Creating coa for company")
    basecoa = instance
    for company in comp:
        COA.objects.create(
            account_head=basecoa.account_head,
            account_subhead=basecoa.account_subhead,
            account_name=basecoa.account_name,
            account_type=basecoa.account_type,
            isdefault=True,
            company_id_id=str(company.company_id)
        )
