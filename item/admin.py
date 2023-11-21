from django.contrib import admin
from item.models.item_model import Item
from item.models.stock_model import Stock
from item.models.tax_name_model import TaxName
from item.models.tax_group_model import TaxGroup
admin.site.register([Item,Stock,TaxName,TaxGroup])
# # Register your models here.
# for m in (InventoryAdjust, Item, ItemDetails, TaxName, TaxGroup, TaxExemption):
#

