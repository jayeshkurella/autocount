from django.contrib import admin
from transaction.models import MasterTransaction,Ledger,Charges
admin.site.register([MasterTransaction,Ledger,Charges])
