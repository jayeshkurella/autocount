from django.contrib import admin
from item.models.item_model import Item
from item.models.stock_model import Stock
admin.site.register([Item,Stock])
# # Register your models here.
# for m in (InventoryAdjust, Item, ItemDetails, TaxName, TaxGroup, TaxExemption):
#

