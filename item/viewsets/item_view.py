#from django.shortcuts import render
import imp
from rest_framework.response import Response
from rest_framework import viewsets, generics
from rest_framework.decorators import api_view
from item.models.item_model import Item
from item.serializers.item_serializers import (ShortItemAllSerializer,ItemSerializer,ItemSerializer_v1,GetItemShortByCompanyIdSerializer)
from transaction .models import MasterTransaction
from coa .models import COA
from company.models import Company
from company.serializers import CompanySerializer ,ShortItemSerializer
from item.models.stock_model import Stock

from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import DjangoModelPermissions, IsAuthenticated
from rest_framework.decorators import api_view, permission_classes,authentication_classes
from rest_framework.renderers import JSONRenderer
from rest_framework.decorators import api_view, renderer_classes
from rest_framework import status
# creating the item to added item table values
class itemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def create(self, request, *args, **kwargs):
        item_data = request.data
        print("item_data", item_data)
        total=float(item_data['opening_stock']) * float(item_data['opening_stock_rate'])
        print('@@@@@@',type(total))
        comp_id = Company.objects.get(company_id=item_data["company_id"])
        #selected inventory account
        inv_id = item_data.get("inventory_account",None)
            
        if inv_id is not None:
            inv_id =COA.objects.get(coa_id=inv_id)
            inventory_account = inv_id.coa_id
        else:
            inv_id=None
            inventory_account = None
        
        pur_id = item_data.get("purchase_account")
            
        if pur_id is not None:
            pur_id =COA.objects.get(coa_id=pur_id)
            purchase_account = pur_id.coa_id
        else:
            pur_id=None
            purchase_account = None
            
        sal_id = item_data.get("sales_account")
            
        if sal_id is not None:
            sal_id =COA.objects.get(coa_id=sal_id)
            sales_account = sal_id.coa_id
        else:
            sal_id=None
            sales_account = None

        serialzier = ItemSerializer_v1(data=request.data)
        if serialzier.is_valid():
            serialzier.save()
        else:
            print(serialzier.errors)
            return Response(serialzier.errors,status=status.HTTP_400_BAD_REQUEST)
        data = serialzier.data
        print(data)
        #Item fields        
        # item_id=Item.objects.create(item_category=item_data['item_category'],
        # name=item_data['name'],
        # unit=item_data['unit'],
        # hsn_code=item_data['hsn_code'],
        # sac=item_data['sac'],
        # sale_price=item_data['sale_price'],
        # cost_price=item_data['cost_price'],
        # sales_account=sales_account,
        # purchase_account=purchase_account,
        # sale_description=item_data['sale_description'],
        # purchase_description=item_data['purchase_description'],
        # tax_preference=item_data['tax_preference'],
        # inter_rate=item_data['inter_rate'],
        # intra_rate=item_data['intra_rate'],
        # exemption_reason=item_data['exemption_reason'],
        # opening_stock=item_data['opening_stock'],
        # opening_stock_rate=item_data['opening_stock_rate'],
        # inventory_account=inventory_account,
        # track_inventory=item_data['track_inventory'],
        # reorder_point=item_data['reorder_point'],
        #
        # total=total,
        # # sale_information=item_data['sale_information'],
        # # purchase_information=item_data['purchase_information'],
        # company_id = comp_id)
        # item_id.save()
        # print("item_id",item_id,type(item_id))
        
        
        # Opeining Balance Journal Transaction Section 
        # the Opening Stock is Greater to opeing balnce trasction 
        #Total = openig stock and opening stock rate  multipliction
        #Transaction Date is added to Ui send the date 
        
        if int(item_data['opening_stock']) >0:
            item=Item.objects.get(item_id=data['item_id'])
            print(item)  
            stock_items=Stock.objects.create(
                    item_id=item.item_id,
                    item_name=item.name,
                    rate=item.opening_stock_rate,
                    amount=item.opening_stock_rate*item.opening_stock,
                    company_id=comp_id,
                    ref_tblname='Item',
                    ref_id=item.item_id,
                    
                    quantity=item.opening_stock,
                    module='Inventory',
                    formname='Opening Stock',
                    stage='Add Stages')
            stock_items.save()
            
            
            
            TO_COA = COA.objects.get(company_id=comp_id,coa_id=item_data['inventory_account'])
            FROM_COA=COA.objects.get(company_id=comp_id,account_name='Opening Balance Adjustment')
            itemmast = MasterTransaction.objects.create(
                L1detail_id=data['item_id'],
                L1detailstbl_name='Item',
                main_module='Item',
                module='Item',
                sub_module='Item',
                transc_deatils='Item',
                banking_module_type='Item',
                journal_module_type='Item',
                #trans_date=item_data["dn_date"],
                trans_status='Manually Added',
                debit=total,
                to_account=FROM_COA.coa_id,
                to_acc_type=TO_COA.account_type,
                to_acc_head=TO_COA.account_head,
                to_acc_subhead=TO_COA.account_subhead,
                to_acc_name=TO_COA.account_name,
                credit=total,
                from_account=FROM_COA.coa_id,
                from_acc_type=FROM_COA.account_type,
                from_acc_head=FROM_COA.account_head,
                from_acc_subhead=FROM_COA.account_subhead,
                from_acc_name=FROM_COA.account_name,
                company_id=comp_id)
            itemmast.save()
            
        
        
        # serializer = ItemSerializer(item_id) #browser
        return Response(data)
#End Item       
class itemList(generics.ListAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    @api_view(['GET']) #@api_view Allow to define function that match http methods
    def itemCreation(self, request):
        item = Item.objects.all()    
        serializer = ItemSerializer(item, many=True)
        return Response(serializer.data)



#getitemshortbycompanyid
@api_view(['GET'])
@renderer_classes([JSONRenderer])
def getitemshortpaginationbycompanyid(request, comp_id):
    # Get the 'limit' and 'offset' parameters from the query string
    limit = int(request.GET.get('limit', 10))  # Default limit is 10 if not provided
    offset = int(request.GET.get('offset', 0))  # Default offset is 0 if not provided

    # Build the response links for pagination
    url = str(request.build_absolute_uri()).split("?")[0]
    response = {
        'next': url + f"?limit={limit}&offset={offset + limit}",
        'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
        "count": Item.objects.filter(company_id=comp_id).count()
    }

    # Get the company object by comp_id and apply pagination
    try:
        company = Company.objects.get(company_id=comp_id)
        items = Item.objects.filter(company_id=company).order_by('-created_date')[offset:offset + limit]
    except Company.DoesNotExist:
        return Response("Company not found.", status=404)

    # Serialize the items and return the paginated response
    response['results'] = ShortItemSerializer(items, many=True).data
    return Response(response)

@api_view(['GET'])
@renderer_classes([JSONRenderer])
def getitemshortbycompanyid(request, comp_id):
   
    
    try:
        company = Company.objects.get(company_id=comp_id)
        items = Item.objects.filter(company_id=company).order_by('-created_date')
    except Company.DoesNotExist:
        return Response("Company not found.", status=404)
    serializer = ItemSerializer(items, many=True)
    return Response(serializer.data)
    # Serialize the items and return the paginated response
    response = ItemSerializer(items, many=True).data
    return Response(response)


@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def ShortItemAll(request,comp_id):
    item = Item.objects.filter(company_id=comp_id)
    serializer = ShortItemAllSerializer(item, many=True)
    return Response(serializer.data)




#getshortDetails
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def ShortItemDetails(request): 
    item = Item.objects.all()   
    serializer = ShortItemSerializer(item, many=True)
    return Response(serializer.data)

#get item short by company id
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def itemshortbycompanyid(request, pk):
    customer = Company.objects.get(company_id=pk)
    serializer = CompanySerializer(customer, many=False)
    return Response(serializer.data)

@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def itemDetail(request, pk):
    item = Item.objects.get(item_id=pk)
    serializer = ItemSerializer(item, many=False)
    return Response(serializer.data)

@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def itemUpdate(request, pk):
    item = Item.objects.get(item_id=pk)
    serializer = ItemSerializer(instance=item, data=request.data)

    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data)



# Item Update Section 
#User can Upadte the item to do But Cuurently no any feature are implemented in item updation
class ItemUpdateViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = Item
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def update(self, request, pk, *args, **kwargs):
            
        item_data=request.data
        item = Item.objects.get(item_id=pk)
        #get the item object with respective id
        total=float(item_data['opening_stock']) * float(item_data['opening_stock_rate'])
        print('@@@@@@',type(total))
        comp_id = Company.objects.get(company_id=item_data["company_id"])
        inv_id = item_data.get("inventory_account")
          
        if inv_id is not None:
            inv_id =COA.objects.get(coa_id=inv_id)
            inventory_account = inv_id.coa_id
        else:
            inv_id=None
            inventory_account = None
        
        pur_id = item_data.get("purchase_account")
            
        if pur_id is not None:
            pur_id =COA.objects.get(coa_id=pur_id)
            purchase_account = pur_id.coa_id
        else:
            pur_id=None
            purchase_account = None
        #user Selected sales account featching in item table   
        sal_id = item_data.get("sales_account")
            
        if sal_id is not None:
            sal_id =COA.objects.get(coa_id=sal_id)
            sales_account = sal_id.coa_id
        else:
            sal_id=None
            sales_account = None
            
            
            
        serializer = ItemSerializer(item, data=item_data)

        if serializer.is_valid():
            item_id=serializer.save()
        
        
                   
        else:
             return Response(serializer.errors, status=400)
        
        serializer = ItemSerializer(item_id)    
        return Response(serializer.data) 
    
    
# Get item details by item name 
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def getItemDetailsByItemName(request,company_id, name):
    
    limit = int(request.GET['limit'])
    offset = int(request.GET['offset'])
    
    url = str(request.build_absolute_uri()).split("?")[0]
    response = {'next': url + f"?limit={limit}&offset={offset + limit}",
                'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
                "count":Item.objects.filter(name__icontains=name,company_id=company_id).count()}
    
    instance = Item.objects.filter(name__icontains=name,company_id=company_id)[offset:offset + limit]
    serializer = ItemSerializer(instance, many=True)
    
    response['results'] = ItemSerializer(instance, many=True).data
    return Response(response)





# Get item details by item type 
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def getItemDetailsByItemCatagory(request, company_id,item_category):
    
    limit = int(request.GET['limit'])
    offset = int(request.GET['offset'])
    
    url = str(request.build_absolute_uri()).split("?")[0]
    response = {'next': url + f"?limit={limit}&offset={offset + limit}",
                'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
                "count":Item.objects.filter(item_category__icontains=item_category,company_id=company_id).count()}
    
    instance = Item.objects.filter(item_category__icontains=item_category,company_id=company_id)[offset:offset + limit]
    serializer = ItemSerializer(instance, many=True)
    
    response['results'] = ItemSerializer(instance, many=True).data
    return Response(response)
