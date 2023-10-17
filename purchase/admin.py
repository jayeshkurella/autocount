from django.contrib import admin
from purchase.models.Bill_model import Bill
from purchase.models.Paymentmade_model import PaymentMade
admin.site.register([Bill,PaymentMade])
# from .models import (Bill,
#                      Bill_Item,
#                      BillJournalTransaction,
#                      DebitItem,
#                      DebitNote,
#                      DebitNoteTransaction,
#                      ExpenseJournalTransaction,
#                      ExpenseRecord,
#                      PaymentMade,
#                      PaymentmadeJournalTransaction,
#                      PO,
#                      PoItem,
#                      TDS,
#                      VendorContact,
#                      Vendor
#                      )

# for m in (Bill,
#           Bill_Item,
#           BillJournalTransaction,
#           DebitItem,
#           DebitNote,
#           DebitNoteTransaction,
#           ExpenseJournalTransaction,
#           ExpenseRecord,
#           PaymentMade,
#           PaymentmadeJournalTransaction,
#           PO,
#           PoItem,
#           TDS,
#           VendorContact,
#           Vendor
#           ):
#     admin.site.register(m)
