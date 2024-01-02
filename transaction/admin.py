from django.contrib import admin
from transaction.models import MasterTransaction,Ledger,Charges,ChargeTransaction
admin.site.register([MasterTransaction,Ledger,Charges,ChargeTransaction])
