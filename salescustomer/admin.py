from django.contrib import admin
from salescustomer.models.Estimate_model import Estimate
from salescustomer.models.Estimated_item_model import EstimatedItem
from salescustomer.models.Recurringinvoice_model import RI
from salescustomer.models.Invoice_model import Invoice
from salescustomer.models.Pr_model import PR

admin.site.register([Estimate,EstimatedItem,RI,Invoice,PR])
