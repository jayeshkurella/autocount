from django.contrib import admin
from purchase.models.Bill_model import Bill
from purchase.models.Paymentmade_model import PaymentMade
from purchase.models.Bill_Item_model import Bill_Item
admin.site.register([Bill,PaymentMade,Bill_Item])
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
