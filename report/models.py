from django.db import models
import uuid
# Create your models here.
from rest_framework import serializers


class Dashboard(models.Model):

    month = models.PositiveIntegerField(default=0)
    company_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    profit_loss = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    purchase = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    sales = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    pr = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    pm = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'dashboard'


class DashboardTotal(models.Model):
    company_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    cash_bank = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    amount_receivable = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    amount_payable = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    invoice_count = models.PositiveIntegerField(default=0)
    bill_count = models.PositiveIntegerField(default=0)

    class Meta:
        managed = False
        db_table = 'dashboard_total'


class AccountReport(models.Model):
    company_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    account_name = models.CharField(max_length=100, blank=True, default='null', null=True)
    account_type = models.CharField(max_length=100, blank=True, default='null', null=True)
    account_head = models.CharField(max_length=100, blank=True, default='null', null=True)
    account_subhead = models.CharField(max_length=100, blank=True, default='null', null=True)
    account = models.CharField(max_length=100, blank=True, default='null', null=True)
    total = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    trans_date = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'account_report'

class AccountBalance(models.Model):
    coa_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    company_id = models.CharField(max_length=100, blank=True, default='null', null=True)
    account_name = models.CharField(max_length=100, blank=True, default='null', null=True)
    account_type = models.CharField(max_length=100, blank=True, default='null', null=True)
    account_head = models.CharField(max_length=100, blank=True, default='null', null=True)
    account_subhead = models.CharField(max_length=100, blank=True, default='null', null=True)
    balance = models.DecimalField(decimal_places=2, max_digits=15, blank=True, null=True)
    label = models.CharField(max_length=100, blank=True, default='null', null=True)
    value = models.CharField(max_length=100, blank=True, default='null', null=True)

    class Meta:
        managed = False
        db_table = 'account_balance'