# #from django.shortcuts import render
# from rest_framework.response import Response
# from rest_framework import viewsets, generics
# from rest_framework.decorators import api_view
# from .models import getstock_on_hand
# from purchase.models import DebitNote,Bill
# from .models import AdjustmentItem, Item, Company
# from .serializers import *#ItemSerializer, ShortItemSerializer, 
# import json
# from operator import itemgetter
# from .models import Adjustment
# from .serializers import AdjustmentSerializer
# import os
# from pathlib import Path
# from transaction .models import MasterTransaction
# from coa .models import COA
# # Create your views here.
# # API for Item
# #POST
# #cretating the Item Post 
# #region
# class itemViewSet(viewsets.ModelViewSet):
#     queryset = Item.objects.all()
#     serializer_class = ItemSerializer
    
#     def create(self, request, *args, **kwargs):
#         item_data = request.data
#         print("item_data", item_data)
#         total=float(item_data['opening_stock']) * float(item_data['opening_stock_rate'])
#         print('@@@@@@',type(total))
#         comp_id = Company.objects.get(company_id=item_data["company_id"])
#         inv_id = item_data.get("inventory_account")
            
#         if inv_id is not None:
#             inv_id =COA.objects.get(coa_id=inv_id)
#             inventory_account = inv_id.coa_id
#         else:
#             inv_id=None
#             inventory_account = None
        
#         pur_id = item_data.get("purchase_account")
            
#         if pur_id is not None:
#             pur_id =COA.objects.get(coa_id=pur_id)
#             purchase_account = pur_id.coa_id
#         else:
#             pur_id=None
#             purchase_account = None
            
#         sal_id = item_data.get("sales_account")
            
#         if sal_id is not None:
#             sal_id =COA.objects.get(coa_id=sal_id)
#             sales_account = sal_id.coa_id
#         else:
#             sal_id=None
#             sales_account = None
        
        
#         #Item fields        
#         item_id=Item.objects.create(item_category=item_data['item_category'],
#         name=item_data['name'],
#         unit=item_data['unit'],
#         hsn_code=item_data['hsn_code'],
#         sac=item_data['sac'],
#         sale_price=item_data['sale_price'],
#         cost_price=item_data['cost_price'],
#         sales_account=sales_account,
#         purchase_account=purchase_account,
#         sale_description=item_data['sale_description'],
#         purchase_description=item_data['purchase_description'],
#         tax_preference=item_data['tax_preference'],  
#         inter_rate=item_data['inter_rate'],
#         intra_rate=item_data['intra_rate'],
#         exemption_reason=item_data['exemption_reason'],
#         opening_stock=item_data['opening_stock'],
#         opening_stock_rate=item_data['opening_stock_rate'],        
#         inventory_account=inventory_account,
#         track_inventory=item_data['track_inventory'],
#         reorder_point=item_data['reorder_point'],
        
#         total=total,
#         # sale_information=item_data['sale_information'],
#         # purchase_information=item_data['purchase_information'],                    
#         company_id = comp_id)
#         item_id.save()
#         print("item_id",item_id,type(item_id))
        
        
#         # Opeining Balance Journal Transaction Section 
#         # the Opening Stock is Greater to opeing balnce trasction 
#         #Total = openig stock and opening stock rate  multipliction
#         #Transaction Date is added to Ui send the date 
        
#         if int(item_data['opening_stock']) >0:
#             item=Item.objects.get(item_id=item_id.item_id)
#             print(item)  
#             stock_items=Stock.objects.create(
#                     item_id=item.item_id,
#                     item_name=item.name,
#                     rate=item.opening_stock_rate,
#                     amount=item.opening_stock_rate*item.opening_stock,
#                     company_id=comp_id,
#                     ref_tblname='Item',
#                     ref_id=item.item_id,
                    
#                     quantity=item.opening_stock,
#                     module='Inventory',
#                     formname='Opening Stock',
#                     stage='Add Stages')
#             stock_items.save()
            
            
            
#             TO_COA = COA.objects.get(company_id=comp_id,coa_id=item_data['inventory_account'])
#             FROM_COA=COA.objects.get(company_id=comp_id,account_name='Opening Balance Adjustment')
#             itemmast = MasterTransaction.objects.create(
#                 L1detail_id=item_id.item_id,
#                 L1detailstbl_name='Item',
#                 main_module='Item',
#                 module='Item',
#                 sub_module='Item',
#                 transc_deatils='Item',
#                 banking_module_type='Item',
#                 journal_module_type='Item',
#                 #trans_date=item_data["dn_date"],
#                 trans_status='Manually Added',
#                 debit=total,
#                 to_account=FROM_COA.coa_id,
#                 to_acc_type=TO_COA.account_type,
#                 to_acc_head=TO_COA.account_head,
#                 to_acc_subhead=TO_COA.account_subhead,
#                 to_acc_name=TO_COA.account_name,
#                 credit=total,
#                 from_account=FROM_COA.coa_id,
#                 from_acc_type=FROM_COA.account_type,
#                 from_acc_head=FROM_COA.account_head,
#                 from_acc_subhead=FROM_COA.account_subhead,
#                 from_acc_name=FROM_COA.account_name,
#                 company_id=comp_id)
#             itemmast.save()
            
        
        
#         serializer = ItemSerializer(item_id) #browser        
#         return Response(serializer.data)
# #endregion
# #End Item       
# class itemList(generics.ListAPIView):
#     queryset = Item.objects.all()
#     serializer_class = ItemSerializer

#     @api_view(['GET']) #@api_view Allow to define function that match http methods
#     def itemCreation(self, request):
#         item = Item.objects.all()    
#         serializer = ItemSerializer(item, many=True)
#         return Response(serializer.data)




# #getitemshortbycompanyid
# @api_view(['GET'])
# def getitemshortbycompanyid(request,comp_id):
#     comapny=Company.objects.get(company_id=comp_id)
#     item = Item.objects.filter(company_id=comapny)   
#     serializer = ItemSerializer(item, many=True)
#     return Response(serializer.data)

# #getshortDetails
# @api_view(['GET'])
# def ShortItemDetails(request): 
#     item = Item.objects.all()   
#     serializer = ShortItemSerializer(item, many=True)
#     return Response(serializer.data)

# #get item short by company id
# @api_view(['GET'])
# def itemshortbycompanyid(request, pk):
#     customer = Company.objects.get(company_id=pk)
#     serializer = CompanySerializer(customer, many=False)
#     return Response(serializer.data)

# @api_view(['GET'])
# def itemDetail(request, pk):
#     item = Item.objects.get(item_id=pk)
#     serializer = ItemSerializer(item, many=False)
#     return Response(serializer.data)

# @api_view(['POST'])
# def itemUpdate(request, pk):
#     item = Item.objects.get(item_id=pk)
#     serializer = ItemSerializer(instance=item, data=request.data)

#     if serializer.is_valid():
#         serializer.save()
#     return Response(serializer.data)




# #This Section is Adjustment Section
# #region
# # Quntity Adjustment 
# #Value Adjustment Section
# class AdjustmentViewSet(viewsets.ModelViewSet):
#     queryset = Adjustment.objects.all()
#     serializer_class =AdjustmentSerializer
#     def create(self, request, *args, **kwargs):
#             Adj_data_converte = request.data
#             print('@@',type(Adj_data_converte))
#             #Adj_data = json.loads(Adj_data_converte)
            
#             Adj_data=Adj_data_converte
           
#             Adj_file_data = request.FILES.get('attach_file')
#             Adj_items=Adj_data['ajustment_items']
#             print(Adj_items)
#             comp_id = Company.objects.get(company_id=Adj_data["company_id"])
#             coa_id = COA.objects.get(coa_id=Adj_data["coa_id"])

#             # Adjustment  fields
#             #All The Ajustment field to use the Serializers Field
#             Adj_serializer = AdjustmentSerializer(data=Adj_data)
#             if Adj_serializer.is_valid():
#                 Adj_id = Adj_serializer.save()
#                 Adj_id.company_id=comp_id
#                 Adj_id.coa_id=coa_id
#                 Adj_id.status='Adjusted'
#                 Adj_id.save()
#             else:
#                 return Response(Adj_serializer.errors)
#             if Adj_file_data is not None:
#                 file_ext = os.path.splitext(Adj_file_data.name)[1]
#                 new_file_path = f'media/Adjustment_{Adj_id.adj_id}{file_ext}'
#                 with open(new_file_path, 'wb+') as destination:
#                     for chunk in Adj_file_data.chunks():
#                         destination.write(chunk)
#                 pth = os.path.join(Path(__file__).parent.parent, new_file_path)
#                 print('file is here', pth)
#                 Adj_id.attach_file = pth
#                 Adj_id.save()
            
#             #Selected Adjsument Item 
#             for item in Adj_items:
#                 item_adj=Item.objects.get(item_id=item["item_id"])
#                 if Stock.objects.filter(item_id=item["item_id"]).exists():
#                         stock_item= Stock.objects.filter(item_id=item_adj.item_id).latest('created_date')
#                         stock_rate=stock_item.rate
#                         stock_out=stock_item.stock_out-item["quantity"]
                       
                        
#                 else:
#                     stock_rate=item_adj.cost_price
#                     print('Stock Rate is Here',stock_rate)
#                     stock_in=item["quantity"]
#                     stock_out=0           
                    
    
#                 print('AAA',item)
#                 adjusted_items = AdjustmentItem.objects.create(adj_id=Adj_id,
#                                                        item_id=item["item_id"],
#                                                        item_name=item["item_name"],
#                                                        changed_value=item["changed_value"],
#                                                        adjusted_value=item["adjusted_value"],
#                                                        rate=stock_rate,
#                                                        #current_value=item["current_value"],
#                                                        adjusted_qty=item['adjusted_qty'])
#                 adjusted_items.save()
            
            
            
#             #User Can Select The Quntity Adjustment This Section Can Execute
#             Quantity=Adj_data['adj_type']
#             if Quantity=='Quantity':
#                 stock_on_hand=item['stock_on_hand']
#                 print('HHHHHHHHHHHHHHHHHH')
#                 item_adj=Item.objects.get(item_id=item["item_id"])
                
#                 print('cost_price',item_adj) 
#                 print('Stock_cost',item_adj.cost_price)       
        
#                 for item in Adj_items:
#                     print(item)
                    
#                     if item['adjusted_qty']<0:
#                         print('stock_hand',stock_on_hand)
#                         print('quantity',item['adjusted_qty'])
#                         adj_qty=stock_on_hand-item['adjusted_qty']
#                         adj_in=item['adjusted_qty']
#                         print('Adj_qunty',adj_qty)
                        
#                     else:
#                         print('stock_hand1',stock_on_hand)
#                         print('quantity1',item['adjusted_qty'])
#                         adj_qty=stock_on_hand+item['adjusted_qty']
#                         adj_in=item['adjusted_qty']
#                         print('Adj_qunty1',adj_qty)
                        
#                     #First Time You Creating the directly Adjustment From 
#                     #So frist time stock table are empty So this situation item cost price 
#                     #item are exist so Stock table item reate assign                
#                     if Stock.objects.filter(item_id=item["item_id"]).exists():
#                         stock_item= Stock.objects.filter(item_id=item_adj.item_id).latest('created_date')
#                         stock_rate=stock_item.rate
#                         stock_amount=stock_item.amount
#                         amount=stock_rate*abs(stock_out)
#                         #stock_out=stock_item.stock_out-item["quantity"]
                        
#                         if adj_in<0:
#                             stock_in=0
#                             stock_out=item["adjusted_qty"]
#                             amount=stock_rate*abs(stock_out)
                            
#                         else:
#                             stock_in=abs(adj_in)
#                             stock_out=0
                            
#                             amount_in=stock_rate*abs(stock_in)
#                             amount=stock_amount+amount_in
                        
#                     else:
#                         stock_rate=item_adj.cost_price
#                         print('Stock Rate is Here',stock_rate)
#                         stock_in=item["quantity"]
#                         stock_out=0
#                         amount=stock_in*abs(stock_rate)           
                        
                   
#                     stock_items=Stock.objects.create(
#                     item_id=item["item_id"],
#                     item_name=item["item_name"],
#                     quantity=item["quantity"],
#                     rate=stock_rate,
#                     stock_out=abs(stock_out),
#                     stock_in=stock_in,
#                     ref_id=Adj_id.adj_id,
#                     company_id=comp_id,
#                     ref_tblname='Adjustment',
#                     amount=amount,
                    
#                     module='Inventory',
#                     formname='Quantity',
#                     stage='Add Stages',
#                     adjusted_qty=item['adjusted_qty'],
#                     date=Adj_data["adj_date"] )
#                     stock_items.save()
                        
#                     #Items Puchase Account And Inventroy Account 
#                     purchase_account=Adj_items[0].get('selected_item_name').get('purchase_account')
#                     inventory_account=Adj_items[0].get('selected_item_name').get('inventory_account')
                        
#                     FROM_COA=COA.objects.get(company_id=comp_id,coa_id=inventory_account)
#                     TO_COA = COA.objects.get(company_id=comp_id,coa_id=purchase_account)
#                     stkmast = MasterTransaction.objects.create(
#                     L1detail_id=Adj_id.adj_id,
#                     L1detailstbl_name='Adjusment',
#                     L2detail_id=stock_items.st_id,
#                     L2detailstbl_name='Stock',
#                     main_module='Inventory',
#                     module='Inventory',
#                     sub_module='Adjusment',
#                     transc_deatils='Adjusment',
#                     banking_module_type='Inventory',
#                     journal_module_type='Inventory',
#                     trans_date=Adj_data["adj_date"],
#                     trans_status='Manually Added',
#                     debit=item["stock_on_hand"],
#                     to_account=FROM_COA.coa_id,
#                     to_acc_type=FROM_COA.account_type,
#                     to_acc_head=FROM_COA.account_head,
#                     to_acc_subhead=FROM_COA.account_subhead,
#                     to_acc_name=FROM_COA.account_name,
#                     credit=item["stock_on_hand"],
#                     from_account=TO_COA.coa_id,
#                     from_acc_type=TO_COA.account_type,
#                     from_acc_head=TO_COA.account_head,
#                     from_acc_subhead=TO_COA.account_subhead,
#                     from_acc_name=TO_COA.account_name,
#                     company_id=comp_id)
#                     stkmast.save()
            
#             #User Can Select the Value AdjustMent This Section Can Excute
#             else:
#                 item_value=Item.objects.get(item_id=Adj_items[0]['selected_item_name'].get('item_id'))
#                 print('Item is herer',item_value)
               
                    
            
#                 stock_items=Stock.objects.create(
#                     item_id=Adj_items[0]['item_id'],
#                     item_name=Adj_items[0]["item_name"],
#                     stock_in=Adj_items[0]["quantity"],
#                     amount=Adj_items[0]["changed_value"],
#                     rate=Adj_items[0]["changed_value"]/Adj_items[0]["stock_on_hand"],
#                     quantity=Adj_items[0]["stock_on_hand"],
                  
#                     ref_id=Adj_id.adj_id,
#                     ref_tblname='Adjustment',
#                     module='Adjustment',
#                     formname='Value',
#                     stage='Add Stages',
#                     date=Adj_data["adj_date"],               
#                     company_id=comp_id)

                    
#                     #=Adj_data.get('adjustment_items')
#                 purchase_account=Adj_items[0].get('selected_item_name').get('purchase_account')
#                 inventory_account=Adj_items[0].get('selected_item_name').get('inventory_account')
                        
#                 FROM_COA=COA.objects.get(company_id=comp_id,coa_id=inventory_account)
#                 TO_COA = COA.objects.get(company_id=comp_id,coa_id=purchase_account)
#                 stkmast = MasterTransaction.objects.create(
#                 L1detail_id=Adj_id.adj_id,
#                 L1detailstbl_name='Adjusment',
#                 L2detail_id=stock_items.st_id,
#                 L2detailstbl_name='Stock',
#                 main_module='Inventory',
#                 module='Inventory',
#                 sub_module='Adjusment',
#                 transc_deatils='Adjusment',
#                 banking_module_type='Inventory',
#                 journal_module_type='Inventory',
#                 trans_date=Adj_data["adj_date"],
#                 trans_status='Manually Added',
#                 debit=Adj_items[0]["stock_on_hand"],
#                 to_account=FROM_COA.coa_id,
#                 to_acc_type=FROM_COA.account_type,
#                 to_acc_head=FROM_COA.account_head,
#                 to_acc_subhead=FROM_COA.account_subhead,
#                 to_acc_name=FROM_COA.account_name,
#                 credit=Adj_items[0]["stock_on_hand"],
#                 from_account=TO_COA.coa_id,
#                 from_acc_type=TO_COA.account_type,
#                 from_acc_head=TO_COA.account_head,
#                 from_acc_subhead=TO_COA.account_subhead,
#                 from_acc_name=TO_COA.account_name,
#                 company_id=comp_id)
#                 stkmast.save()
                
#             serializer = AdjustmentSerializer(Adj_id)   
#             return Response(serializer.data)


# #endregion
# #END Adjustment 










# # Inventory valution FIFO Method
# #region
# #stk_out is the get the sales side the data  filter item wise
# #stk_in is the get the purchase side the data filter item wise
# #FIFO methos is the Purchase the last item and remaing the last quantity is multiplication
# @api_view(['GET'])
# def getFIFOstock_details(request,item_id):
#     items= Stock.objects.filter(item_id=item_id)
#     stk_out=Stock.objects.filter(item_id=item_id).exclude(stock_out=0).order_by('created_date')
#     stk_in=Stock.objects.filter(item_id=item_id).exclude(stock_in=0).order_by('created_date')
#     print('Stock in value',stk_in)
#     st_sum = 0
#     # Stock out Sum
#     for st_out_item in stk_out:
#         st_sum = st_sum + st_out_item.stock_out
#     print("Sum Of Stockout", st_sum)
#     st_in_sum = 0
#     in_qty_sum = 0
#     #Stock in sum and claculation 
#     for st_in_item in stk_in:
        
#         print("Iteration: ", st_in_item.stock_in, st_in_item.rate, st_in_item.amount, st_in_item.created_date)
#         st_in = st_sum-st_in_item.stock_in
#         print(f"{st_in} = {st_sum}-{st_in_item.stock_in}")
#         if st_in > 0:
#             print("Ignore this item")
#             st_sum = st_in

#         else:
#             print("Consider this item")
#             st_in_sum = st_in_sum+st_in_item.rate*st_in*-1
#             in_qty_sum = in_qty_sum + st_in *-1
#             st_sum = 0
#             date=st_in_item.date,
#             in_ref=st_in_item.ref_id
#             formname=st_in_item.formname
#             print('QQQQ',formname)
#             if formname == 'Bill':
#                 get_in_ref=Bill.objects.filter(bill_id=in_ref)
#                 print('Bill is here',type(get_in_ref))
#             else:
#                 get_in_ref=DebitNote.objects.filter(dn_id=in_ref)
#                 print('Debit Note is Herer')
#             for get_in_refs in get_in_ref:
#                 get_in_refs=get_in_refs

           
#         print("-----------------")

#     print(st_in_sum)
#     print('last value',stk_in.last())
#     #print('last stock rate', stk_in.last().rate)
#     print(f"remining quantity: {in_qty_sum}")
#     inserializer = StockSerializer(stk_in, many=True)
#     in_data=inserializer.data
#     outserializer = StockSerializer(stk_out, many=True)
#     out_data=outserializer.data
#     adjustment_serializer=AdjStockSerializer(items,many=True)
    
#     stk_out
#     all_response = {
#             'stock_in_data': in_data,
#             'stock_out_data': out_data,
#             'total':st_in_sum,
#             # 'last value':stk_in.last(),
#             'last stock rate': stk_in.last().rate,
#             'remining quantity': {in_qty_sum},
#             'in_date':date,
#             'in_ref':get_in_refs.convt_type,
#             'adjustment_data':adjustment_serializer.data
#             # 'quantity':st_in_item.quantity,
    
            
#         }
#     return Response(all_response)
# #endregion
# #End FIFO Section

# # Inventory valution LIFO Method
# #region
# #stk_out is the get the sales side the data  filter item wise
# #stk_in is the get the purchase side the data filter item wise
# #LIFO methos is the Purchase the last item and remaing the last quantity is multiplication is dec order

# @api_view(['GET'])
# def getLIFOstock_details(request,item_id):
#     items= Stock.objects.filter(item_id=item_id)
#     stk_out=Stock.objects.filter(item_id=item_id,).exclude(stock_out=0).order_by('-created_date')
#     stk_in=Stock.objects.filter(item_id=item_id,).exclude(stock_in=0).order_by('-created_date')
#     print('Stock in value',stk_in)
#     st_sum = 0
#     # Stock out Sum
#     for st_out_item in stk_out:
#         st_sum = st_sum + st_out_item.stock_out
#     print("Sum Of Stockout", st_sum)
#     st_in_sum = 0
#     in_qty_sum = 0
#     #Stock in sum and claculation 
#     for st_in_item in stk_in:
        
#         print("Iteration: ", st_in_item.stock_in, st_in_item.rate, st_in_item.amount, st_in_item.created_date)
#         st_in = st_sum-st_in_item.stock_in
#         print(f"{st_in} = {st_sum}-{st_in_item.stock_in}")
#         if st_in > 0:
#             print("Ignore this item")
#             st_sum = st_in

#         else:
#             print("Consider this item")
#             st_in_sum = st_in_sum+st_in_item.rate*st_in*-1
#             in_qty_sum = in_qty_sum + st_in *-1
#             st_sum = 0
#         print("-----------------")

#     print(st_in_sum)
#     print('last value',stk_in.last())
#     print('last stock rate', stk_in.last().rate)
#     print(f"remining quantity: {in_qty_sum}")
#     inserializer = StockSerializer(stk_in, many=True)
#     in_data=inserializer.data
#     outserializer = StockSerializer(stk_out, many=True)
#     out_data=outserializer.data
#     all_response = {
#             'stock_in_data': in_data,
#             'stock_out_data': out_data,
#             'total':st_in_sum,
#             # 'last value':stk_in.last(),
#             'last stock rate': stk_in.last().rate,
#             'remining quantity': {in_qty_sum}
    
            
#         }
#     return Response(all_response)
# #endregion
# #END LIFO Section
 
    
# #WAC Cost Section
# #region 
# @api_view(['GET'])
# def getWACstock_details(request,item_id):
#     items= Stock.objects.filter(item_id=item_id)
#     stk_out=Stock.objects.filter(item_id=item_id,).exclude(stock_out=0).order_by('created_date')
#     stk_in=Stock.objects.filter(item_id=item_id,).exclude(stock_in=0).order_by('created_date')
#     print('Stock in value',stk_in)
#     st_sum = 0
#     for st_out_item in stk_out:
#         st_sum = st_sum + st_out_item.stock_out
#     print("Sum Of Stockout", st_sum)
#     st_in_sum = 0
#     in_qty_sum = 0
#     sum_stock_in=0
#     sum_stock_amount=0
#     for st_in_item in stk_in:
        
#         print("Iteration: ", st_in_item.stock_in, st_in_item.rate, st_in_item.amount, st_in_item.created_date)
#         st_in = st_sum-st_in_item.stock_in
#         print(f"{st_in} = {st_sum}-{st_in_item.stock_in}")
#         if st_in > 0:
#             print("Ignore this item")
#             st_sum = st_in

#         else:
#             print("Consider this item")
#             st_in_sum = st_in_sum+st_in_item.rate*st_in*-1
#             in_qty_sum = in_qty_sum + st_in *-1
#             st_sum = 0
#             print("-----------------")
#     for sum_stockin_item in stk_in:
#         sum_stock_in = sum_stock_in + sum_stockin_item.stock_in
#         sum_stock_amount = sum_stock_amount + sum_stockin_item.amount
   
        
        
        
#     wac_rate=sum_stock_amount/sum_stock_in
#     total_wac=wac_rate*in_qty_sum
   
#     print("stock in sum",sum_stock_in)
#     print("sum of stock in amount",sum_stock_amount)
#     print("Sum of Stock in / remaing quantity",wac_rate)
#     print(f"remaining quantity: {in_qty_sum}")
#     print("remaining qty * wac rate",total_wac)
#     inserializer = StockSerializer(stk_in, many=True)
#     in_data=inserializer.data
#     outserializer = StockSerializer(stk_out, many=True)
#     out_data=outserializer.data
#     inserializer = StockSerializer(stk_in, many=True)
#     in_data=inserializer.data
#     outserializer = StockSerializer(stk_out, many=True)
#     out_data=outserializer.data
#     all_response = {
#             'stock_in_data': in_data,
#             'stock_out_data': out_data,
#             'stock in sum':sum_stock_in,
#             'sum of stock in amount':sum_stock_amount,
#             'Sum of Stock in / remaing quantity':wac_rate,
#             'remaining quantity': {in_qty_sum},
#             'remaining qty * wac rate':total_wac
            
#         }
#     return Response(all_response)
# #endregion
# #End WAC






# #getitemshortbycompanyid
# #All the Stock Item Get In Company Id Wise
# @api_view(['GET'])
# def getstockitemamountvalue(request,item_id):
#     try:
#         stock_item = Stock.objects.filter(item_id=item_id).latest('created_date')
#     except Stock.DoesNotExist:
#         stock_item=None
#         #return the This data Becasue Ui Side Calcultation time Some Error Occurs
#         return Response({'stock_on_hand':0})
#     response_list=[]
#     response_dict = {"Item_Name":stock_item.item_name,"Stock_Id":stock_item.st_id,"Item_id":stock_item.item_id,"Amount":stock_item.amount,"Stock_on_hand":stock_item.stock_on_hand}
#     response_list.append(response_dict)
#     return Response(response_list)

# #Get The Stock Item By Item Id wise 
# #getreportshortbyitemid
# @api_view(['GET'])
# def getitemstockreport(request,from_date,to_date,comp_id):
#     item= Item.objects.filter(created_date__date__range=(from_date, to_date), company_id=comp_id)
#     print(item.query)
#     response_list = []
#     for items in item:
#         item_track=items.track_inventory
#         print('items is tracked',)
#         if item_track is False:
#             continue
        
#         item_id=items.item_id
#         print('item is here',item_id)
#         try:
#             stock_item = Stock.objects.filter(item_id=item_id).latest('created_date')
#         except Stock.DoesNotExist:
#             continue
        
#         print(stock_item)
#         stk_out=Stock.objects.filter(item_id=item_id,).exclude(stock_out=0).order_by('created_date')
#         stk_in=Stock.objects.filter(item_id=item_id,).exclude(stock_in=0).order_by('created_date')
        
#         st_out_sum = 0
#         for st_out_item in stk_out:
#             st_out_sum = st_out_sum + st_out_item.stock_out
#         st_in_sum = 0
#         for st_in_item in stk_in:
#             st_in_sum = st_in_sum + st_in_item.stock_in
            
#         st_in_hand=getstock_on_hand(item_id)
        
#         serializer = StockSerializer(stock_item)
#         n_data=serializer.data
        
#         response_dict = {"rate":stock_item.rate,"Amount":stock_item.amount,"Item_id":stock_item.item_id,"Item_Name":stock_item.item_name,"Stock_In":st_in_sum,"Stock_Out":st_out_sum,"Stock_in_Hand":st_in_hand}
#         response_list.append(response_dict)
#     return Response(response_list)



# # Adjustment Short View
# @api_view(['GET'])
# def adjustmentshortbycompanyid(request, company_id):
#     company = Company.objects.get(company_id=company_id)
#     ad = Adjustment.objects.filter(company_id=company)
#     serializer = AdjustmentSerializer(ad, many=True)  #JoinDebitNoteItemSerializer  
#     return Response(serializer.data)#
# #Adjustment Full view
# @api_view(['GET'])
# def addjustmentfullview(request, adj_id):
#     #company = Company.objects.get(company_id=company_id)
#     ad = Adjustment.objects.filter(adj_id=adj_id)
#     serializer = JoinAdjustmentAndAdjustItemSerializer(ad, many=True) 
#     return Response(serializer.data)







# #getitemshortbycompanyid
# #All the Stock Item Get In Company Id Wise
# @api_view(['GET'])
# def getstockiteminventoyvalution(request,item_id,):
#     try:
#         stock_items = Stock.objects.filter(item_id=item_id)
#     except Stock.DoesNotExist:
#         stock_item=None
#         #return the This data Becasue Ui Side Calcultation time Some Error Occurs
#         return Response({'stock_on_hand':0})
#     response_list=[]
#     for stock_item in stock_items:
#         pass
      
#         response_dict = {"Item_name":stock_item.item_name,"Date":stock_item.date,"Transaction_Details":stock_item.formname,"Quantity":stock_item.quantity,"Unit_Cost":stock_item.rate,"Stock_on_hand":stock_item.stock_on_hand,"Amount":stock_item.amount}
#         response_list.append(response_dict)
#     return Response(response_list)




# class ItemUpdateViewSet(viewsets.ModelViewSet):
#     queryset = Item.objects.all()
#     serializer_class = Item
#     def update(self, request, pk, *args, **kwargs):
#             #dxfxfddfc
#         item_data=request.data
#         item = Item.objects.get(item_id=pk)
        
#         total=float(item_data['opening_stock']) * float(item_data['opening_stock_rate'])
#         print('@@@@@@',type(total))
#         comp_id = Company.objects.get(company_id=item_data["company_id"])
#         inv_id = item_data.get("inventory_account")
            
#         if inv_id is not None:
#             inv_id =COA.objects.get(coa_id=inv_id)
#             inventory_account = inv_id.coa_id
#         else:
#             inv_id=None
#             inventory_account = None
        
#         pur_id = item_data.get("purchase_account")
            
#         if pur_id is not None:
#             pur_id =COA.objects.get(coa_id=pur_id)
#             purchase_account = pur_id.coa_id
#         else:
#             pur_id=None
#             purchase_account = None
            
#         sal_id = item_data.get("sales_account")
            
#         if sal_id is not None:
#             sal_id =COA.objects.get(coa_id=sal_id)
#             sales_account = sal_id.coa_id
#         else:
#             sal_id=None
#             sales_account = None
            
            
            
#         serializer = ItemSerializer(item, data=item_data)

#         if serializer.is_valid():
#             item_id=serializer.save()
        
        
                   
#         else:
#              return Response(serializer.errors, status=400)
        
#         serializer = ItemSerializer(item_id)    
#         return Response(serializer.data) 