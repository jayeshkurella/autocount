from rest_framework import serializers
from item.models.item_model import Item
from item.models.stock_model import getstock_on_hand
#All the Item Are return by this Serializers and this 
#serializer are used all information send Add Api
class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        exclude = ['qr_code']
        # depth=1

class ItemSerializer_v1(serializers.ModelSerializer):
    class Meta:
        model = Item
        exclude = ['qr_code']


#This Serializer is used to expected item serializers    
class ShortItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = ['item_id','coa_id','name','item_description','opening_stock_rate','sales_account',
        'opening_stock','unit','hsn_code','sac','exemption_reason','sale_price','cost_price','item_category','track_inventory']
    def to_representation(self, instance):
        # Call the parent `to_representation` method to get the default representation
        data = super().to_representation(instance)
        try:
            data['stock_quantity'] = getstock_on_hand(instance.item_id)
        except:
            data['stock_quantity'] = 0
        return data


GstItem = [
    {"label": "Non-Taxable", "value": "Non-Taxable", "group": "non_tax_group"},
    {"label": "Out of Scope", "value": "Out of Scope", "group": "non_tax_group"},
    {"label": "Non-GST Supply", "value": "Non-GST Supply", "group": "non_tax_group"},
    {"label": "GST0 [0%]", "value": "0", "group": "tax_group"},
    {"label": "GST5 [5%]", "value": "5", "group": "tax_group"},
    {"label": "GST12 [12%]", "value": "12", "group": "tax_group"},
    {"label": "GST18 [18%]", "value": "18", "group": "tax_group"},
    {"label": "GST28 [28%]", "value": "28", "group": "tax_group"},
]

IGstItem = [
  { "label": "IGST0 [0%]", "value": "0","group":"tax_group" },
  { "label": "IGST5 [5%]", "value": "5" ,"group":"tax_group"},
  { "label": "IGST12 [12%]", "value": "12" ,"group":"tax_group"},
  { "label": "IGST18 [18%]", "value": "18" ,"group":"tax_group"},
  { "label": "IGST28 [28%]", "value": "28" ,"group":"tax_group"}
]

class ShortItemAllSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = ['sales_account','purchase_account','sale_price','track_inventory','cost_price']

    def to_representation(self, instance):
        # Customize the representation of the serialized data
        representation = super().to_representation(instance)
        representation['label'] = instance.name
        representation['value'] = instance.item_id
        inter_rate = instance.inter_rate
        intra_rate = instance.intra_rate
        tax_rate= None
        tax_type = None
        tax_name = intra_rate
        i_tax_rate = None
        i_tax_type = None
        i_tax_name = inter_rate
        if intra_rate:
            filtered_items = list(filter(lambda x:x['label'] == tax_name,GstItem))
            if filtered_items:
                item = filtered_items[0]
                tax_rate = item['value']
                tax_type = item['group']
        representation['tax_name'] = tax_name
        representation['tax_rate'] = tax_rate
        representation['tax_type'] = tax_type
        if inter_rate:
            filtered_items = list(filter(lambda x:x['label'] == i_tax_name,IGstItem))
            if filtered_items:
                item = filtered_items[0]
                i_tax_rate = item['value']
                i_tax_type = item['group']
        representation['i_tax_name'] = i_tax_name
        representation['i_tax_rate'] = i_tax_rate
        representation['i_tax_type'] = i_tax_type
        representation['stock_quantity'] = getstock_on_hand(instance.item_id)

        return representation
# serializer for get item short by company id with needed fields (v)
class GetItemShortByCompanyIdSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = ['name', 'sale_price', 'unit', 'opening_stock_rate', 'item_category', 'item_id','opening_stock','coa_id']
        
        