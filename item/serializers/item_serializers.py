from rest_framework import serializers
from item.models.item_model import Item
from item.models.stock_model import getstock_on_hand
#All the Item Are return by this Serializers and this 
#serializer are used all information send Add Api
class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        exclude = ['qr_code']
        depth=1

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

class ShortItemAllSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = ['sales_account','purchase_account','sale_price','track_inventory']

    def to_representation(self, instance):
        # Customize the representation of the serialized data
        representation = super().to_representation(instance)
        representation['label'] = instance.name
        representation['value'] = instance.item_id

        return representation
# serializer for get item short by company id with needed fields (v)
class GetItemShortByCompanyIdSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = ['name', 'sale_price', 'unit', 'opening_stock_rate', 'item_category', 'item_id','opening_stock','coa_id']
        
        