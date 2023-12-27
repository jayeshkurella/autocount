import imp
from rest_framework.response import Response
from rest_framework import viewsets, generics
from rest_framework.decorators import api_view
from item.models.item_model import Item
from transaction .models import MasterTransaction
from coa .models import COA
from company.models import Company
from item.models.stock_model import Stock
import os
from pathlib import Path

from item.models.adjustment_model import Adjustment
from item.serializers.adjustment_serializers import (AdjustmentSerializer,JoinAdjustmentAndAdjustItemSerializer,
                                                     AdjustmentSerializerForShortView)
from item.models.adjustment_item_model import AdjustmentItem

from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import DjangoModelPermissions, IsAuthenticated
from rest_framework.decorators import api_view, permission_classes,authentication_classes
from rest_framework.renderers import JSONRenderer
from rest_framework.decorators import api_view, renderer_classes

class AdjustmentViewSet(viewsets.ModelViewSet):
    queryset = Adjustment.objects.all()
    serializer_class =AdjustmentSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]

    def create(self, request, *args, **kwargs):
            Adj_data_converte = request.data
            print('@@',type(Adj_data_converte))
            #Adj_data = json.loads(Adj_data_converte)
            
            Adj_data=Adj_data_converte
           
            Adj_file_data = request.FILES.get('attach_file')
            Adj_items=Adj_data['ajustment_items']
            print(Adj_items)
            comp_id = Company.objects.get(company_id=Adj_data["company_id"])
            coa_id = COA.objects.get(coa_id=Adj_data["coa_id"])

            # Adjustment  fields
            #All The Ajustment field to use the Serializers Field
            Adj_serializer = AdjustmentSerializer(data=Adj_data)
            if Adj_serializer.is_valid():
                Adj_id = Adj_serializer.save()
                Adj_id.company_id=comp_id
                Adj_id.coa_id=coa_id
                Adj_id.status='Adjusted'
                Adj_id.save()
            else:
                return Response(Adj_serializer.errors)
            if Adj_file_data is not None:
                file_ext = os.path.splitext(Adj_file_data.name)[1]
                new_file_path = f'media/Adjustment_{Adj_id.adj_id}{file_ext}'
                with open(new_file_path, 'wb+') as destination:
                    for chunk in Adj_file_data.chunks():
                        destination.write(chunk)
                pth = os.path.join(Path(__file__).parent.parent, new_file_path)
                print('file is here', pth)
                Adj_id.attach_file = pth
                Adj_id.save()
            
            #Selected Adjsument Item 
            for item in Adj_items:
                item_adj=Item.objects.get(item_id=item["item_id"])
                if Stock.objects.filter(item_id=item["item_id"]).exists():
                        stock_item= Stock.objects.filter(item_id=item_adj.item_id).latest('created_date')
                        stock_rate=stock_item.rate
                        stock_out=stock_item.stock_out-item["quantity"]
                       
                        
                else:
                    stock_rate=item_adj.cost_price
                    print('Stock Rate is Here',stock_rate)
                    stock_in=item["quantity"]
                    stock_out=0           
                    
    
                print('AAA',item)
                adjusted_items = AdjustmentItem.objects.create(adj_id=Adj_id,
                                                       item_id=item["item_id"],
                                                       item_name=item["item_name"],
                                                       changed_value=item["changed_value"],
                                                       adjusted_value=item["adjusted_value"],
                                                       rate=stock_rate,
                                                       #current_value=item["current_value"],
                                                       adjusted_qty=item['adjusted_qty'])
                adjusted_items.save()
            
            
            
            #User Can Select The Quntity Adjustment This Section Can Execute
            Quantity=Adj_data['adj_type']
            if Quantity=='Quantity':
                stock_on_hand=item['stock_on_hand']
                print('HHHHHHHHHHHHHHHHHH')
                item_adj=Item.objects.get(item_id=item["item_id"])
                
                print('cost_price',item_adj) 
                print('Stock_cost',item_adj.cost_price)       
        
                for item in Adj_items:
                    print(item)
                    
                    if item['adjusted_qty']<0:
                        print('stock_hand',stock_on_hand)
                        print('quantity',item['adjusted_qty'])
                        adj_qty=stock_on_hand-item['adjusted_qty']
                        adj_in=item['adjusted_qty']
                        print('Adj_qunty',adj_qty)
                        
                    else:
                        print('stock_hand1',stock_on_hand)
                        print('quantity1',item['adjusted_qty'])
                        adj_qty=stock_on_hand+item['adjusted_qty']
                        adj_in=item['adjusted_qty']
                        print('Adj_qunty1',adj_qty)
                        
                    #First Time You Creating the directly Adjustment From 
                    #So frist time stock table are empty So this situation item cost price 
                    #item are exist so Stock table item reate assign                
                    if Stock.objects.filter(item_id=item["item_id"]).exists():
                        stock_item= Stock.objects.filter(item_id=item_adj.item_id).latest('created_date')
                        stock_rate=stock_item.rate
                        stock_amount=stock_item.amount
                        amount=stock_rate*abs(stock_out)
                        #stock_out=stock_item.stock_out-item["quantity"]
                        
                        if adj_in<0:
                            stock_in=0
                            stock_out=item["adjusted_qty"]
                            amount=stock_rate*abs(stock_out)
                            
                        else:
                            stock_in=abs(adj_in)
                            stock_out=0
                            
                            amount_in=stock_rate*abs(stock_in)
                            amount=stock_amount+amount_in
                        
                    else:
                        stock_rate=item_adj.cost_price
                        print('Stock Rate is Here',stock_rate)
                        stock_in=item["quantity"]
                        stock_out=0
                        amount=stock_in*abs(stock_rate)           
                        
                   
                    stock_items=Stock.objects.create(
                    item_id=item["item_id"],
                    item_name=item["item_name"],
                    quantity=item["quantity"],
                    rate=stock_rate,
                    stock_out=abs(stock_out),
                    stock_in=stock_in,
                    ref_id=Adj_id.adj_id,
                    company_id=comp_id,
                    ref_tblname='Adjustment',
                    amount=amount,
                    
                    module='Inventory',
                    formname='Quantity',
                    stage='Add Stages',
                    adjusted_qty=item['adjusted_qty'],
                    date=Adj_data["adj_date"] )
                    stock_items.save()
                        
                    #Items Puchase Account And Inventroy Account 
                    purchase_account=Adj_items[0].get('selected_item_name').get('purchase_account')
                    inventory_account=Adj_items[0].get('selected_item_name').get('inventory_account')
                        
                    FROM_COA=COA.objects.get(company_id=comp_id,coa_id=inventory_account)
                    TO_COA = COA.objects.get(company_id=comp_id,coa_id=purchase_account)
                    stkmast = MasterTransaction.objects.create(
                    L1detail_id=Adj_id.adj_id,
                    L1detailstbl_name='Adjusment',
                    L2detail_id=stock_items.st_id,
                    L2detailstbl_name='Stock',
                    main_module='Inventory',
                    module='Inventory',
                    sub_module='Adjusment',
                    transc_deatils='Adjusment',
                    banking_module_type='Inventory',
                    journal_module_type='Inventory',
                    trans_date=Adj_data["adj_date"],
                    trans_status='Manually Added',
                    debit=item["stock_on_hand"],
                    to_account=FROM_COA.coa_id,
                    to_acc_type=FROM_COA.account_type,
                    to_acc_head=FROM_COA.account_head,
                    to_acc_subhead=FROM_COA.account_subhead,
                    to_acc_name=FROM_COA.account_name,
                    credit=item["stock_on_hand"],
                    from_account=TO_COA.coa_id,
                    from_acc_type=TO_COA.account_type,
                    from_acc_head=TO_COA.account_head,
                    from_acc_subhead=TO_COA.account_subhead,
                    from_acc_name=TO_COA.account_name,
                    company_id=comp_id)
                    stkmast.save()
            
            #User Can Select the Value AdjustMent This Section Can Excute
            else:
                item_value=Item.objects.get(item_id=Adj_items[0]['selected_item_name'].get('item_id'))
                print('Item is herer',item_value)
               
                    
            
                stock_items=Stock.objects.create(
                    item_id=Adj_items[0]['item_id'],
                    item_name=Adj_items[0]["item_name"],
                    stock_in=Adj_items[0]["quantity"],
                    amount=Adj_items[0]["changed_value"],
                    rate=Adj_items[0]["changed_value"]/Adj_items[0]["stock_on_hand"],
                    quantity=Adj_items[0]["stock_on_hand"],
                  
                    ref_id=Adj_id.adj_id,
                    ref_tblname='Adjustment',
                    module='Adjustment',
                    formname='Value',
                    stage='Add Stages',
                    date=Adj_data["adj_date"],               
                    company_id=comp_id)

                    
                    #=Adj_data.get('adjustment_items')
                purchase_account=Adj_items[0].get('selected_item_name').get('purchase_account')
                inventory_account=Adj_items[0].get('selected_item_name').get('inventory_account')
                        
                FROM_COA=COA.objects.get(company_id=comp_id,coa_id=inventory_account)
                TO_COA = COA.objects.get(company_id=comp_id,coa_id=purchase_account)
                stkmast = MasterTransaction.objects.create(
                L1detail_id=Adj_id.adj_id,
                L1detailstbl_name='Adjusment',
                L2detail_id=stock_items.st_id,
                L2detailstbl_name='Stock',
                main_module='Inventory',
                module='Inventory',
                sub_module='Adjusment',
                transc_deatils='Adjusment',
                banking_module_type='Inventory',
                journal_module_type='Inventory',
                trans_date=Adj_data["adj_date"],
                trans_status='Manually Added',
                debit=Adj_items[0]["stock_on_hand"],
                to_account=FROM_COA.coa_id,
                to_acc_type=FROM_COA.account_type,
                to_acc_head=FROM_COA.account_head,
                to_acc_subhead=FROM_COA.account_subhead,
                to_acc_name=FROM_COA.account_name,
                credit=Adj_items[0]["stock_on_hand"],
                from_account=TO_COA.coa_id,
                from_acc_type=TO_COA.account_type,
                from_acc_head=TO_COA.account_head,
                from_acc_subhead=TO_COA.account_subhead,
                from_acc_name=TO_COA.account_name,
                company_id=comp_id)
                stkmast.save()
                
            serializer = AdjustmentSerializer(Adj_id)   
            return Response(serializer.data)





# Adjustment Short View
@api_view(['GET'])
@renderer_classes([JSONRenderer])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def adjustmentshortbycompanyid(request, company_id):
    
    # Get the 'limit' and 'offset' parameters from the query string
    limit = int(request.GET.get('limit', 10))  # Default limit is 10 if not provided
    offset = int(request.GET.get('offset', 0))  # Default offset is 0 if not provided
    
    # Build the response links for pagination
    url = str(request.build_absolute_uri()).split("?")[0]
    response = {
        'next': url + f"?limit={limit}&offset={offset + limit}",
        'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
        "count": Item.objects.filter(company_id=company_id).count()
    }
    
    # Get the company object by comp_id and apply pagination
    try:
        company = Company.objects.get(company_id=company_id)
        items = Item.objects.filter(company_id=company).order_by('-created_date')[offset:offset + limit]
    except Company.DoesNotExist:
        return Response("Company not found.", status=404)

    response['results'] = AdjustmentSerializerForShortView(items, many=True).data  #JoinDebitNoteItemSerializer
    print(response['results'])
    return Response(response)


#Adjustment Full view
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def addjustmentfullview(request, adj_id):
    #company = Company.objects.get(company_id=company_id)
    ad = Adjustment.objects.filter(adj_id=adj_id)
    serializer = JoinAdjustmentAndAdjustItemSerializer(ad, many=True) 
    return Response(serializer.data)



# Get item details by item type 
@api_view(['GET'])
#@authentication_classes([TokenAuthentication])
#@permission_classes([IsAuthenticated])
def getAdjustmentDetailsByItemName(request, name):
    
    limit = int(request.GET['limit'])
    offset = int(request.GET['offset'])
    
    url = str(request.build_absolute_uri()).split("?")[0]
    response = {'next': url + f"?limit={limit}&offset={offset + limit}",
                'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
                "count":Item.objects.count()}
    
    instance = Item.objects.filter(name__icontains=name)[offset:offset + limit]
    serializer = AdjustmentSerializer(instance, many=True)
    
    response['results'] = AdjustmentSerializer(instance, many=True).data
    return Response(response)


# Get item details by item type 
@api_view(['GET'])
#@authentication_classes([TokenAuthentication])
#@permission_classes([IsAuthenticated])
def getAdjustmentDetailsBystatus(request, track_inventory):
    
    limit = int(request.GET['limit'])
    offset = int(request.GET['offset'])
    
    url = str(request.build_absolute_uri()).split("?")[0]
    response = {'next': url + f"?limit={limit}&offset={offset + limit}",
                'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
                "count":Item.objects.count()}
    
    instance = Item.objects.filter(track_inventory__icontains=track_inventory)[offset:offset + limit]
    serializer = AdjustmentSerializer(instance, many=True)
    
    response['results'] = AdjustmentSerializer(instance, many=True).data
    return Response(response)
