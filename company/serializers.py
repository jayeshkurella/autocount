from rest_framework import serializers
from .models import Company, Branch
from registration.models import Subscribe

from item.serializers.item_serializers import ShortItemSerializer

#This Serializers Are Used All the Company Details 
class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields =  '__all__'

    def to_representation(self,instance):
        ret = super().to_representation(instance)
        obj = instance.subscribe_companies.all()[0]
        ret['paid'] = obj.get_plan_subscribe()
        # ret['services'] = obj.plan.
        return ret
#This Serilazers Used to only company name ans State return

class AllCompanyNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ['company_id', 'company_name','state','financial_year','user','logo_image']

class BranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = '__all__'
        #depth=1

class ShortBranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = ['branch_id','company_id','branch_name','gstin','transaction_series','address']
        depth=1
        
        
# class CompanySerializer(serializers.ModelSerializer): 
#     #company_items=ShortItemSerializer(many=True) #Nested Serilizations
#     class Meta:
#         model = Company
#         fields = ['company_id','company_name','company_items']
        