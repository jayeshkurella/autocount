from rest_framework import serializers
from item.models.item_model import Item

#All the Item Are return by this Serializers and this 
#serializer are used all information send Add Api
class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = '__all__'
        depth=1
        
#This Serializer is used to expected item serializers    
class ShortItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = ['item_id','coa_id','name','item_description','opening_stock_rate','sales_account',
        'opening_stock','unit','hsn_code','sac','exemption_reason','sale_price','cost_price','item_category']        
        
        
# serializer for get item short by company id with needed fields (v)
class GetItemShortByCompanyIdSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = ['name', 'sale_price', 'unit', 'opening_stock_rate', 'item_category', 'item_id','opening_stock','coa_id']
        
        