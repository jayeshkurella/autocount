from django.contrib import admin
from transaction.models import MasterTransaction,Ledger
admin.site.register([MasterTransaction,Ledger])
