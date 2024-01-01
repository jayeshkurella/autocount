import json
import os
import pandas as pd
import datetime
from pathlib import Path
from wsgiref.util import FileWrapper

from django.template.loader import get_template
from django.views.generic import View
from django.http import HttpResponse, FileResponse
from purchase.printing.generate_dn import generate_dn_pdf

from rest_framework.response import Response
from rest_framework import viewsets, generics, mixins
from rest_framework.decorators import api_view
from purchase.serializers.Vendor_serializers import VendordDNSerializer
from purchase.models.Debitnote_model import DebitNote
from company.models import Company,Company_Year
from company.serializers import CompanySerializer
from purchase.serializers.Debitnote_serializers import DebitnoteSerializer,ShortDebitNoteSerializer,JoinDebitNoteItemSerializer,FoRPaginationShortDebitNoteSerializer
from purchase.models import DebitItem
from utility import render_to_pdf
from purchase.models.Vendor_model import Vendor
from coa.models import COA
from transaction.models import MasterTransaction
from purchase.models.Bill_model import Bill
from item.models.item_model import Item
from item.models.stock_model import Stock
from utility import save_attach_file
from purchase.serializers.DebitItem_serializers import UpdatesDebitnoteItemSerializer,DebitNoteItemSerializer
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import DjangoModelPermissions, IsAuthenticated
from rest_framework.decorators import api_view, permission_classes,authentication_classes

#Debit note File Download Section
class DebitnoteFileDownloadListAPIView(generics.ListAPIView):

    def get(self, request, debitnote_id, format=None):
        queryset = DebitNote.objects.get(dn_id=debitnote_id)
        if queryset.attach_file:
            file_handle = queryset.attach_file.path
            if os.path.exists(file_handle):
                document = open(file_handle, 'rb')
                response = HttpResponse(FileWrapper(
                    document), content_type='application/msword')
                response['Content-Disposition'] = 'attachment; filename="%s"' % queryset.attach_file.name
                return response
            else:
                return HttpResponse("File Not Found")
        else:
            return HttpResponse("No File Found")

#######################################################

#Debit note Generating the Pdf
class DebitnoteGeneratePdf(View):
    def get(self, request, debitnote_id, *args, **kwargs):
        debitnote = DebitNote.objects.get(dn_id=debitnote_id)
        # Get The Debitnote By debitnote id
        # and Then Serialize the data
        serializer = DebitnoteSerializer(debitnote)
        print(serializer.data)
        # get the Company data In Debitnote (company_id) related
        print(debitnote.company_id.company_id)
        company = Company.objects.get(
            company_id=debitnote.company_id.company_id)
        # Serialize the data in Comapny
        company_serializer = CompanySerializer(company)
        print("##################################")
        print(serializer.data)
        print("##################################")
        print("Company Data", company_serializer.data)
        print("##################################")
        template = get_template('invoice.html')
        # Create the empty Dictionary in
        context = dict()
        # Add the Company and Invoice Data in Dictionary (Means Combine the data)
        context.update(dict(serializer.data))
        context.update(dict(company_serializer.data))
        html = template.render(context)

        return HttpResponse(html)

#####################

#Debit Note Download the pdf
class DebitnoteDownloadPdf(View):
    def get(self, request, *args, **kwargs):

        # getting the template
        pdf_path = render_to_pdf('invoice.html')

        filename = "debitnote_%s.pdf" % ("12341231")
        content = "attachment; filename='%s'" % (filename)

        # rendering the template

        with open(pdf_path, 'r') as f:
            file_data = f.read()

        # sending response
        response = FileResponse(file_data, as_attachment=True,
                                filename='hello.pdf', content_type='application/pdf')
        response['Content-Disposition'] = content
        return response

#############################################################

# get credit note journal transaction details by cn id





@api_view(['GET'])
@permission_classes([IsAuthenticated])
@authentication_classes([TokenAuthentication])
def debitnoteDetail(request, pk):
    debitnote = DebitNote.objects.get(id=pk)
    serializer = DebitnoteSerializer(debitnote, many=False)
    return Response(serializer.data)

#Debit Function Based Post Api
@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def debitnoteUpdate(request, pk):
    debitnote = DebitNote.objects.get(dn_id=pk)
    serializer = DebitnoteSerializer(instance=debitnote, data=request.data)

    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data)

# dnshortbycompanyid


@api_view(['GET'])
#@authentication_classes([TokenAuthentication])
#@permission_classes([IsAuthenticated])
def dnshortbycompanyid(request, comp_id):
    
    # Get the 'limit' and 'offset' parameters from the query string
    limit = int(request.GET.get('limit', 10))  # Default limit is 10 if not provided
    offset = int(request.GET.get('offset', 0))  # Default offset is 0 if not provided

    # Build the response links for pagination
    url = str(request.build_absolute_uri()).split("?")[0]
    response = {
        'next': url + f"?limit={limit}&offset={offset + limit}",
        'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
        "count": DebitNote.objects.count()
    }

    # Get the company object by comp_id and apply pagination
    try:
        company = Company.objects.get(company_id=comp_id)
        items = DebitNote.objects.filter(company_id=company).order_by('-created_date')[offset:offset + limit]
    except Company.DoesNotExist:
        return Response("Company not found.", status=404)

    # Serialize the items and return the paginated response
    response['results'] = FoRPaginationShortDebitNoteSerializer(items, many=True).data
    return Response(response)

    
    
    company = Company.objects.get(company_id=comp_id)
    dn = DebitNote.objects.filter(company_id=company)
    serializer = ShortDebitNoteSerializer(dn, many=True)  #JoinDebitNoteItemSerializer  
    return Response(serializer.data)




# api for get bill by company id and bill id
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])  
def download_dn_data(request, comp_id,dn_id):
    company = Company.objects.get(company_id=comp_id)
    dn = DebitNote.objects.get(dn_id=dn_id)
    # here filter the object of bill id and company id
    dnnote = DebitNote.objects.filter(
        company_id=comp_id,dn_id=dn_id).order_by('created_date')
    output_pdf=f"DN_{datetime.datetime.now().timestamp()}.pdf"
    serializers = JoinDebitNoteItemSerializer(dnnote, many=True)
    print("**************************",serializers.data)
    html = generate_dn_pdf(data=serializers.data,output_path=os.path.join("media",output_pdf))
    response = {"html_data": html, "filename": output_pdf}
    # return Response(response)
    return Response(response)

def download_dn(request, file_name):
    file_path = f"media/{file_name}"
   # with codecs.open(file_path, 'r',encoding="utf8",errors='ignore') as f:            
    response = FileResponse(open(file_path,'rb'),as_attachment=True)
    #response = FileResponse(file_data, as_attachment=True,                              
    return response
################################################################################

#Debit note item All The APi View is use and Attache file dowmloade path retuen in This Class
class DebitNoteItemGenericAPIView(generics.GenericAPIView, mixins.ListModelMixin, mixins.RetrieveModelMixin):
    queryset = DebitNote.objects.all()
    serializer_class = JoinDebitNoteItemSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def get(self, request, pk=None):
        if pk:
            return_data = self.retrieve(request, pk).data
            return_data['attach_file'] = 'purchase/debitnotefile_download/{}/'.format(
                pk)
            return Response({
                'data': return_data
            })
        return self.list(request)



#Debit note Class Serializer
class DebitnoteItemViewSet(viewsets.ModelViewSet):
    queryset = DebitNote.objects.all()
    serializer_class = DebitnoteSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    # here is the entry for dabit note
    def create(self, request, *args, **kwargs):
        dn_data_converte = request.data['data']

      
        # Debitnote Convert Str to Dict Code
        debitnote_data = json.loads(dn_data_converte)
       # debitnote_data=dn_data_converte
        debit_note_items = debitnote_data["debit_note_items"]
        dn_file_data = request.FILES.get('attach_file')
        print("debitnote_data", type(dn_file_data))
        print("Hjerrrrrrrrrrrrrrrrrrrrrrrrr",debit_note_items)
        
        vendor_id = debitnote_data["vendor_id"]
        if vendor_id is not None:
            vendor_id = Vendor.objects.get(vendor_id=vendor_id)  
            
            
        comp_id = debitnote_data["company_id"]
        if comp_id is not None:
            comp_id = Company.objects.get(company_id=comp_id)
            
        company_year_id=debitnote_data.get("company_year_id")
        if company_year_id is not None:
            company_year_id=Company_Year.objects.get(company_year_id=company_year_id)
    
        bill_id=debitnote_data.get("bill_id")
        if bill_id is not None:
            bill_id=Bill.objects.get(bill_id=bill_id)

        # debit note fields
        dn_serializer = DebitnoteSerializer(data=debitnote_data)
        if dn_serializer.is_valid():
            debitnote_id = dn_serializer.save()
            debitnote_id.attach_file = dn_file_data
            debitnote_id.save()
        else:
            return Response(dn_serializer.errors)
        
        # check if the is_convertwd is true    
        if debitnote_id.is_converted == True:
            if debitnote_id.From_convt_type == "Estimate to Invoice":
                print("*********************", debitnote_id.is_converted)
                
                # Assign the relevant fields from the estimate object to the invoice object:            
                debitnote_id.From_convt_id = debitnote_data['convt_id']
                debitnote_id.From_convt_ref_no = debitnote_data['convt_ref_no']
                debitnote_id.From_convt_serial = debitnote_data['convt_serial']
                debitnote_id.From_is_converted = debitnote_data["is_converted"]
                print("////////////////////////////////////////", debitnote_id.From_is_converted)
                debitnote_id.From_convt_type = debitnote_data['convt_type']
                debitnote_id.save() 
                
                print("OHHHHHHHHHHHHHHHHH")
                
                # Get estimate by converted id 
                est = Bill.objects.get(est_id=debitnote_data['convt_id'])
                print("estimate Object is Here", debitnote_id.From_convt_id)
                if not est.To_is_converted:
                    est.To_convt_id = debitnote_data.From_convt_id
                    est.To_convt_ref_no = debitnote_data.From_convt_ref_no
                    est.To_convt_serial = debitnote_data.From_convt_serial
                    est.To_is_converted = debitnote_data.From_is_converted
                    est.To_convt_type = debitnote_data.From_convt_type
                    est.save()
                else:
                    return Response("This Estimate Already Converted")
        
        



        print("debitnote_created", debitnote_id, type(debitnote_id))
        #chart of account is get the Account Payables
        account_payable =COA.get_account_paybles(comp_id)
        
        for item in debitnote_data['debit_note_items']:
            # Created the debitnote items entries. for one debitnote many items to be created.
            debitnoteed_items = DebitItem.objects.create(dn_id=debitnote_id,
                                                         item_id=Item.objects.get(
                                                             item_id=item["item_id"]),
                                                         coa_id=COA.objects.get(
                                                             coa_id=item["coa_id"]),
                                                         item_name=item["item_name"],
                                                         rate=item["rate"],
                                                         quantity=item["quantity"],
                                                         tax_rate=item["tax_rate"],
                                                         tax_name=item["tax_name"],
                                                         tax_type=item["tax_type"],
                                                        # taxamount=item["taxamount"],
                                                         igst_amount=item['igst_amount'],
                                                         cgst_amount=item['cgst_amount'],
                                                         sgst_amount=item['sgst_amount'],
                                                         amount=item["amount"])
            
            
            
            
            # Find all the unique coa_id and calculate their sum of amounts
                    
            
            
            
            
            #This Section is Stock Main Section 
            #All The Value Save In Stock Table Section
            #The Sales Stock Value To Be Decrease means Stock Out field be
            item_value=Item.objects.get(item_id=item["item_id"])
            items_inventory=debitnote_data.get('debit_note_items')
            track_inventory=items_inventory[0].get('selected_item_name',{}).get('track_inventory')
            inv_item_coa=items_inventory[0].get('selected_item_name',{}).get('inventory_account')
            
            print('inventory item coa',inv_item_coa)
                    
            if track_inventory==True:
                
       
                stk_in=Stock.objects.filter(item_id=item["item_id"]).exclude(stock_in=0).order_by('created_date')
                stk_out=Stock.objects.filter(item_id=item["item_id"]).exclude(stock_out=0).order_by('created_date')        
              
                print(stk_out)
                stock_int_items = stk_in
                already_stock_out_items =stk_out
                item_to_sell = item["quantity"]
                print('item_to_sell',item_to_sell)

                # -------------------------------------------------

                # Check if the stock is available
                sum_of_stock_in = sum([_.stock_in for _ in stock_int_items])
                print('sum of stock in',sum_of_stock_in)
                sum_of_stock_in_amount = sum([_.amount for _ in stock_int_items])
                print("sum_of_stock_in_amount", sum_of_stock_in_amount)

                sum_of_already_stock_out = sum([_.stock_out for _ in already_stock_out_items])
                print("sum_of_already_stock_out", sum_of_already_stock_out)

                if sum_of_stock_in - (sum_of_already_stock_out + item_to_sell) < 0:
                    print("Stock not available")
                    return Response('Stock Not Avilable')

                print("Stock available")
                current_stock=sum_of_stock_in-sum_of_already_stock_out
                print('item is herer',item_value.item_id)        
                current_assets_last_stock=Stock.objects.filter(item_id=item_value.item_id).latest('created_date')
                print("current Assets_vlaue",current_assets_last_stock.amount)
                future_stock_outs = []
                for stock_in_item in stock_int_items:
                    print(stock_in_item)
                    
                    if item_to_sell==0:
                        print('Item Are not selled')
                        break
                    else:
                        if sum_of_already_stock_out - stock_in_item.stock_in >= 0:
                            print("\tItem fully sold")
                            sum_of_already_stock_out = sum_of_already_stock_out - stock_in_item.stock_in
                            print("\tRemaining already sold items: ", sum_of_already_stock_out)
                            continue

                        if sum_of_already_stock_out > 0:
                            print("\tItem partially unsold")
                            remaining_unsold_items = stock_in_item.stock_in - sum_of_already_stock_out
                            print("\tRemaining unsold items", remaining_unsold_items)
                            sum_of_already_stock_out = 0
                        else:
                            print("\tItem fully unsold")
                            remaining_unsold_items = stock_in_item.stock_in
                        
                        if item_to_sell > remaining_unsold_items:
                            print("\tMore items need to be sold")
                            print(f"\tSelling {remaining_unsold_items} items")
                            
                            future_stock_outs=Stock.objects.create(
                            item_id=item["item_id"],
                            item_name=item["item_name"],
                            stock_out=remaining_unsold_items,
                            ref_id=debitnote_id.dn_id,
                            amount=current_assets_last_stock.amount- remaining_unsold_items*stock_in_item.rate,
                            rate=stock_in_item.rate,
                            ref_tblname='Debit Note',
                            quantity=remaining_unsold_items,
                            #stock_on_hand=current_stock-remaining_unsold_items,
                            formname='Debit Note',
                            module='Purchase',
                            stage='Add Stages',
                            date=debitnote_data["dn_date"],                
                            company_id=comp_id)
                            current_assets_last_stock.amount = current_assets_last_stock.amount- remaining_unsold_items*stock_in_item.rate
                            current_stock = current_stock-remaining_unsold_items
                            
                                
                            #Stock(0, remaining_unsold_items, stock_in_item.rate)
                            item_to_sell = item_to_sell - remaining_unsold_items
                            print(f"\t{item_to_sell} still needed by the buyer")
                        else:
                            print(f"\tSelling {item_to_sell} items")
                            future_stock_outs=Stock.objects.create(
                            item_id=item["item_id"],
                            item_name=item["item_name"],
                            stock_out=item_to_sell,
                            ref_id=debitnote_id.dn_id,
                            amount=current_assets_last_stock.amount- item_to_sell*stock_in_item.rate,
                            rate=stock_in_item.rate,
                            quantity=item_to_sell,
                            ref_tblname='DebitNote',
                            #stock_on_hand=current_stock-item_to_sell,
                            module='Purchase',
                            formname='Debit Note',
                            stage='Add Stages',
                            date=debitnote_data["dn_date"],                
                            company_id=comp_id)
                            
                            #append(Stock(0, item_to_sell, stock_in_item.rate))
                            item_to_sell = 0
                            


        #This Section Is Stock Journal Transaction 
        #Stock Charetd Account name is Inventory Assets
                    # print('item rate',future_stock_outs.rate)
                    # print('item quantity',future_stock_outs.quantity)
                    
                        print('Journa created starts')
                        account_payable =  COA.objects.get(company_id=comp_id,coa_id=inv_item_coa)
                        TO_COA = COA.objects.get(company_id=comp_id, coa_id=item['coa_id'])
                        stkmast = MasterTransaction.objects.create(
                            L1detail_id=debitnote_id.dn_id,
                            L1detailstbl_name='DebitNote',
                            L2detail_id=future_stock_outs.st_id,
                            L2detailstbl_name='Stock',
                            main_module='Purchase',
                            module='DebitNote',
                            sub_module='DebitNote',
                            transc_deatils='DebitNote',
                            banking_module_type='DebitNote',
                            journal_module_type='DebitNote',
                            trans_date=debitnote_data["dn_date"],
                            trans_status='Manually Added',
                            debit=future_stock_outs.rate*future_stock_outs.quantity,
                            to_account=TO_COA.coa_id,
                            to_acc_type=TO_COA.account_type,
                            to_acc_head=TO_COA.account_head,
                            to_acc_subhead=TO_COA.account_subhead,
                            to_acc_name=TO_COA.account_name,
                            credit=future_stock_outs.rate*future_stock_outs.quantity,
                            from_account=account_payable.coa_id,
                            from_acc_type=account_payable.account_type,
                            from_acc_head=account_payable.account_head,
                            from_acc_subhead=account_payable.account_subhead,
                            from_acc_name=account_payable.account_name,
                            company_id=comp_id,
                            vendor_id=vendor_id)
                        stkmast.save()
                        print(stkmast.from_acc_type)
            
        # 0%GST and 0%IGST Calculation
        #0% Tax Is User Select
        # Zero_tax=debitnote_data
        # TAX_name=Zero_tax['debit_note_items'][0]
        # GST_TAX=None
        # GST_TAX=TAX_name['selected_tax_name']
        
        # if GST_TAX is not None:
        #     GST_TAX=TAX_name['selected_tax_name']['tax_name']
        # else:
        #     pass
        Zero_tax=debitnote_data.get('debit_note_items')
        GST_TAX=None
        GST_TAX=Zero_tax[0]
        
        if GST_TAX==Zero_tax[0].get('selected_tax_name') is not None:
            GST_TAX=Zero_tax[0].get('selected_tax_name',{}).get('tax_name')
        else:
            pass

        IGST_TAX=GST_TAX
        if GST_TAX=='GST0 [0%]':
            Both_Tax=GST_TAX   
            
        else:
            Both_Tax=None
           
        if IGST_TAX=='IGST0 [0%]':
            IGST_0=IGST_TAX
        else:
            IGST_0=None
        
        transaction_list = [] #This Empty List added the append 
        if float(debitnote_data['cgst_total'])>0 or Both_Tax:
            transaction_list.append(["Input CGST", "cgst_total"],)
        if float(debitnote_data['sgst_total'])>0 or Both_Tax:
            transaction_list.append(["Input SGST", "sgst_total"])
        if float(debitnote_data['igst_total'])>0 or IGST_0:
            transaction_list.append(["Input SGST", "igst_total"],)       
        
        for transaction in transaction_list:
            FROM_COA = COA.objects.get(company_id=comp_id,account_name=transaction[0])
            #transaction list of index is 0
            dnmast = MasterTransaction.objects.create(
                L1detail_id=debitnote_id.dn_id,
                L1detailstbl_name='Debit Note',
                main_module='Purchase',
                module='Purchase',
                sub_module='DebitNote',
                transc_deatils='Debit Note Transaction',
                banking_module_type='Debit Note',
                journal_module_type='Debit Note',
                trans_date=debitnote_data["dn_date"],
                trans_status='Manually Added',
                debit=debitnote_data[transaction[1]],
                to_account=account_payable.coa_id,
                to_acc_type=account_payable.account_type,
                to_acc_head=account_payable.account_head,
                to_acc_subhead=account_payable.account_subhead,
                to_acc_name=account_payable.account_name,
                credit=debitnote_data[transaction[1]],
                from_account=FROM_COA.coa_id,
                from_acc_type=FROM_COA.account_type,
                from_acc_head=FROM_COA.account_head,
                from_acc_subhead=FROM_COA.account_subhead,
                from_acc_name=FROM_COA.account_name,
                company_id=comp_id,
                vendor_id=vendor_id)
            dnmast.save()
                                                         

# Commenting By Shubham
# region This a transaction without Master Transaction
# This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Database

        

        print("Ohhhhhh Transaction Has Started")    
        account_payable = COA.get_account_paybles(comp_id)
        # Loop through each unique coa_id
        
        for debit_note_item in debit_note_items:
            
            FROM_COA = COA.objects.get(company_id=comp_id,coa_id=debit_note_item['coa_id'])
            dnmast = MasterTransaction.objects.create(
                L1detail_id=debitnote_id.dn_id,
                L1detailstbl_name='Debit Note',
                main_module='Purchase',
                module='Purchase',
                sub_module='DebitNote',
                transc_deatils='Debit Note Transaction',
                banking_module_type='Debit Note',
                journal_module_type='Debit Note',
                trans_date=debitnote_data["dn_date"],
                trans_status='Manually Added',
                debit=debit_note_item['amount'],
                to_account=account_payable.coa_id,
                to_acc_type=account_payable.account_type,
                to_acc_head=account_payable.account_head,
                to_acc_subhead=account_payable.account_subhead,
                to_acc_name=account_payable.account_name,
                credit=debit_note_item['amount'],
                from_account=FROM_COA.coa_id,
                from_acc_type=FROM_COA.account_type,
                from_acc_head=FROM_COA.account_head,
                from_acc_subhead=FROM_COA.account_subhead,
                from_acc_name=FROM_COA.account_name,
                company_id=comp_id,
                vendor_id=vendor_id)
            dnmast.save()
            print('Sucessfully complted')
        
        #     #amount is debit and credit side
            

        #user can select the Discount this block will be excuted
        if debitnote_data['discount']!=0:
            discount_account=debitnote_data['discount_account']
            #TO_COA =COA.objects.get(company_id=comp_id, coa_id=discount_account)
            TO_COA =COA.objects.get(company_id=comp_id, account_subhead="Account Payables")
            FROM_COA =COA.objects.get(coa_id=account_payable.coa_id)
            dnmast = MasterTransaction.objects.create(
                L1detail_id=debitnote_id.dn_id,
                L1detailstbl_name='Debit Note',
                main_module='Purchase',
                module='Purchase',
                sub_module='DebitNote',
                transc_deatils='Debit Note Transaction',
                banking_module_type='Debit Note',
                journal_module_type='Debit Note',
                trans_date=debitnote_data["dn_date"],
                trans_status='Manually Added',
                debit=debitnote_data['discount'],
                to_account=TO_COA.coa_id,
                to_acc_type=TO_COA.account_type,
                to_acc_head=TO_COA.account_head,
                to_acc_subhead=TO_COA.account_subhead,
                to_acc_name=TO_COA.account_name,
                credit=debitnote_data['discount'],
                from_account=FROM_COA.coa_id,
                from_acc_type=FROM_COA.account_type,
                from_acc_head=FROM_COA.account_head,
                from_acc_subhead=FROM_COA.account_subhead,
                from_acc_name=FROM_COA.account_name,
                company_id=comp_id,
                vendor_id=vendor_id)
            dnmast.save()
        serializer = DebitnoteSerializer(debitnote_id)  # browser
        return Response(serializer.data)
            
#endregion
#End Debit Note Section        




#get the debit note status by vendor id
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def getdnstatusopenbyvendorid(request,pk):
   queryset = Vendor.objects.get(pk=pk)
   serializer=VendordDNSerializer(queryset)
   return Response(serializer.data)






#Debit note item by dn id through featch the data
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def getdebitnoteitembydn_id(request, dn_id):
    object = DebitItem.objects.filter(dn_id=dn_id)
    serializer = UpdatesDebitnoteItemSerializer(object, many=True)
    return Response(serializer.data)        




#Debit note update Section
class DebitnoteUpdate3ViewSet(viewsets.ModelViewSet):
    queryset = DebitNote.objects.all()
    serializer_class = DebitnoteSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def update(self, request, pk, *args, **kwargs):
        debitnote_data=request.data
        debitnote = DebitNote.objects.get(dn_id=pk)
        comp_id = Company.objects.get(company_id=debitnote_data["company_id"])
        ven_id = Vendor.objects.get(
            vendor_id=debitnote_data["vendor_id"])
        
        #account receivable varibale are declaret the chart of account of to side from item and taxation Section 
        #and Discount time this chartof Account is From Side
       
        # Invoice Item Looping
        debitnote_item_list=[]
        for debitnote_item_data in debitnote_data['debit_note_items']:
           # Item are find Out Section
            debitnote_item_list.append(debitnote_item_data['item_id'])
          
            try:
                try:
                    debitnote_item = DebitItem.objects.get(item_id=debitnote_item_data['item_id'],dn_id=debitnote.dn_id)
                    
                except KeyError:
                    debitnote_item=None
                    
                  
                        
            except DebitItem.DoesNotExist:
                debitnote_item=None
            
            # Invoice Item Are Find the update this Code Section   
            if debitnote_item is not None:
                
                item_serializer=DebitNoteItemSerializer(debitnote_item,data=debitnote_item_data)
                if item_serializer.is_valid():
                    item_serializer.save()
                else:
                    return Response(item_serializer.errors, status=400)
                   
            else:
                try:
                    # Get The Chart Of Account and item Id Of the Item Related
                    coa=COA.objects.get(coa_id=debitnote_item_data["coa_id"])
                    item=Item.objects.get(item_id=debitnote_item_data["item_id"])
                except KeyError:
                    coa=None
                    item=None
                
                try:
                    #Item Does Not Exist Of Invoice item To Creating The Invoice Item Section
                   debitnoteed_items = DebitItem.objects.create(dn_id=debitnote,
                                                         item_id=Item.objects.get(
                                                             item_id=debitnote_item_data["item_id"]),
                                                         coa_id=COA.objects.get(
                                                             coa_id=debitnote_item_data["coa_id"]),
                                                         item_name=debitnote_item_data["item_name"],
                                                         rate=debitnote_item_data["rate"],
                                                         quantity=debitnote_item_data["quantity"],
                                                         tax_rate=debitnote_item_data["tax_rate"],
                                                         tax_name=debitnote_item_data["tax_name"],
                                                         tax_type=debitnote_item_data["tax_type"],
                                                         taxamount=debitnote_item_data["taxamount"],
                                                         igst_amount=debitnote_item_data['igst_amount'],
                                                         cgst_amount=debitnote_item_data['cgst_amount'],
                                                         sgst_amount=debitnote_item_data['sgst_amount'],
                                                         amount=debitnote_item_data["amount"])
                except KeyError:
                    pass                 
                
                    
                
        del_item = DebitItem.objects.filter(dn_id=debitnote.dn_id).exclude(item_id__in=debitnote_item_list).delete()      
        #this Section Is Invoice Data Update Serializer Through
        serializer = DebitnoteSerializer(debitnote, data=debitnote_data)

        if serializer.is_valid():
            debitnote_id=serializer.save()
            
            # return Response({"data":serializer.data})
        else:
             return Response(serializer.errors, status=400)
         
         
        stock_item_list=[]
        stock_transactiom_item_list=[]
      
        for debitnote_item_stock in debitnote_data['debit_note_items']:
            stock_item_list.append(debitnote_item_stock['item_id'])
            try:
                stock_item=Stock.objects.get(item_id=debitnote_item_stock['item_id'],ref_id=debitnote.dn_id)
                item_value=Item.objects.get(item_id=debitnote_item_stock["item_id"])
                current_assets_last_stock=Stock.objects.filter(item_id=item_value.item_id).latest('created_date')
                # stock_serializer=StockSerializer(stock_item,data=invoice_item_data)
                print("updating stock", debitnote_item_stock['quantity'], debitnote_item_stock['item_id'])
                stock_item.stock_out=float (debitnote_item_stock['quantity'])
                stock_item.rate=float (current_assets_last_stock.rate)
                stock_item.amount=float(current_assets_last_stock.rate) * float(debitnote_item_stock['quantity'])
                stock_item.quantity=float (debitnote_item_stock['quantity'])
                stock_item.save()
                stock_transactiom_item_list.append(stock_item)
            except Stock.DoesNotExist:
            
            
                item_value=Item.objects.get(item_id=debitnote_item_stock["item_id"])
                items_inventory=debitnote_data.get('debit_note_items')
                track_inventory=items_inventory[0].get('selected_item_name',{}).get('track_inventory')
                inv_item_coa=items_inventory[0].get('selected_item_name',{}).get('inventory_account')
                
                print('inventory item coa',inv_item_coa)
                        
                if track_inventory==True:
                    
        
                    stk_in=Stock.objects.filter(item_id=debitnote_item_stock["item_id"]).exclude(stock_in=0).order_by('created_date')
                    stk_out=Stock.objects.filter(item_id=debitnote_item_stock["item_id"]).exclude(stock_out=0).order_by('created_date')        
                
                    print(stk_out)
                    stock_int_items = stk_in
                    already_stock_out_items =stk_out
                    item_to_sell = debitnote_item_stock["quantity"]
                    print('item_to_sell',item_to_sell)

                    # -------------------------------------------------

                    # Check if the stock is available
                    sum_of_stock_in = sum([_.stock_in for _ in stock_int_items])
                    print('sum of stock in',sum_of_stock_in)
                    sum_of_stock_in_amount = sum([_.amount for _ in stock_int_items])
                    print("sum_of_stock_in_amount", sum_of_stock_in_amount)

                    sum_of_already_stock_out = sum([_.stock_out for _ in already_stock_out_items])
                    print("sum_of_already_stock_out", sum_of_already_stock_out)

                    if sum_of_stock_in - (sum_of_already_stock_out + item_to_sell) < 0:
                        print("Stock not available")
                        return Response('Stock Not Avilable')

                    print("Stock available")
                    current_stock=sum_of_stock_in-sum_of_already_stock_out
                    print('item is herer',item_value.item_id)        
                    current_assets_last_stock=Stock.objects.filter(item_id=item_value.item_id).latest('created_date')
                    print("current Assets_vlaue",current_assets_last_stock.amount)
                    future_stock_outs = []
                    for stock_in_item in stock_int_items:
                        print(stock_in_item)
                        
                        if item_to_sell==0:
                            print('Item Are not selled')
                            break
                        else:
                            if sum_of_already_stock_out - stock_in_item.stock_in >= 0:
                                print("\tItem fully sold")
                                sum_of_already_stock_out = sum_of_already_stock_out - stock_in_item.stock_in
                                print("\tRemaining already sold items: ", sum_of_already_stock_out)
                                continue

                            if sum_of_already_stock_out > 0:
                                print("\tItem partially unsold")
                                remaining_unsold_items = stock_in_item.stock_in - sum_of_already_stock_out
                                print("\tRemaining unsold items", remaining_unsold_items)
                                sum_of_already_stock_out = 0
                            else:
                                print("\tItem fully unsold")
                                remaining_unsold_items = stock_in_item.stock_in
                            
                            if item_to_sell > remaining_unsold_items:
                                print("\tMore items need to be sold")
                                print(f"\tSelling {remaining_unsold_items} items")
                                
                                future_stock_outs=Stock.objects.create(
                                item_id=debitnote_item_stock["item_id"],
                                item_name=debitnote_item_stock["item_name"],
                                stock_out=remaining_unsold_items,
                                ref_id=debitnote_id.dn_id,
                                amount=current_assets_last_stock.amount- remaining_unsold_items*stock_in_item.rate,
                                rate=stock_in_item.rate,
                                ref_tblname='Debit Note',
                                quantity=remaining_unsold_items,
                                #stock_on_hand=current_stock-remaining_unsold_items,
                                formname='Debit Note',
                                module='Purchase',
                                stage='Add Stages',
                                date=debitnote_data["dn_date"],                
                                company_id=comp_id)
                                current_assets_last_stock.amount = current_assets_last_stock.amount- remaining_unsold_items*stock_in_item.rate
                                current_stock = current_stock-remaining_unsold_items
                                
                                    
                                #Stock(0, remaining_unsold_items, stock_in_item.rate)
                                item_to_sell = item_to_sell - remaining_unsold_items
                                print(f"\t{item_to_sell} still needed by the buyer")
                            else:
                                print(f"\tSelling {item_to_sell} items")
                                future_stock_outs=Stock.objects.create(
                                item_id=debitnote_item_stock["item_id"],
                                item_name=debitnote_item_stock["item_name"],
                                stock_out=item_to_sell,
                                ref_id=debitnote_id.dn_id,
                                amount=current_assets_last_stock.amount- item_to_sell*stock_in_item.rate,
                                rate=stock_in_item.rate,
                                quantity=item_to_sell,
                                ref_tblname='DebitNote',
                                #stock_on_hand=current_stock-item_to_sell,
                                module='Purchase',
                                formname='Debit Note',
                                stage='Add Stages',
                                date=debitnote_data["dn_date"],                
                                company_id=comp_id)
                                
                                #append(Stock(0, item_to_sell, stock_in_item.rate))
                                item_to_sell = 0
                                


            #This Section Is Stock Journal Transaction 
            #Stock Charetd Account name is Inventory Assets
                        # print('item rate',future_stock_outs.rate)
                        # print('item quantity',future_stock_outs.quantity)
                        
                            print('Journa created starts')
                            account_payable =  COA.objects.get(company_id=comp_id,coa_id=inv_item_coa)
                            TO_COA = COA.objects.get(company_id=comp_id, coa_id=debitnote_item_stock['coa_id'])
                            stkmast = MasterTransaction.objects.create(
                                L1detail_id=debitnote_id.dn_id,
                                L1detailstbl_name='DebitNote',
                                L2detail_id=future_stock_outs.st_id,
                                L2detailstbl_name='Stock',
                                main_module='Purchase',
                                module='DebitNote',
                                sub_module='DebitNote',
                                transc_deatils='DebitNote',
                                banking_module_type='DebitNote',
                                journal_module_type='DebitNote',
                                trans_date=debitnote_data["dn_date"],
                                trans_status='Manually Added',
                                debit=future_stock_outs.rate*future_stock_outs.quantity,
                                to_account=TO_COA.coa_id,
                                to_acc_type=TO_COA.account_type,
                                to_acc_head=TO_COA.account_head,
                                to_acc_subhead=TO_COA.account_subhead,
                                to_acc_name=TO_COA.account_name,
                                credit=future_stock_outs.rate*future_stock_outs.quantity,
                                from_account=account_payable.coa_id,
                                from_acc_type=account_payable.account_type,
                                from_acc_head=account_payable.account_head,
                                from_acc_subhead=account_payable.account_subhead,
                                from_acc_name=account_payable.account_name,
                                company_id=comp_id,
                                vendor_id=ven_id)
                            stkmast.save()
                            print(stkmast.from_acc_type)
        
        
        
        
        # 0%GST and 0%IGST Calculation
        #0% Tax Is User Select
        Zero_tax=debitnote_data.get('debit_note_items')
        GST_TAX=None
        if GST_TAX==Zero_tax[0]is not None:
            GST_TAX=Zero_tax[0].get('selected_tax_name',{}).get('tax_name')
        
        
            
        else:
            pass
    

        IGST_TAX=GST_TAX
        if GST_TAX=='GST0 [0%]':
            Both_Tax=GST_TAX   
            
        else:
            Both_Tax=None
           
        if IGST_TAX=='IGST0 [0%]':
            IGST_0=IGST_TAX
        else:
            IGST_0=None

        transaction_list = [] #This Empty List added the append 
        if float(debitnote_data['cgst_total'])>0 or Both_Tax:
            transaction_list.append(["Input CGST", "cgst_total"],)
        if float(debitnote_data['sgst_total'])>0 or Both_Tax:
            transaction_list.append(["Input SGST", "sgst_total"])
        if float(debitnote_data['igst_total'])>0 or IGST_0:
            transaction_list.append(["Input SGST", "igst_total"],)       
        
        
        acc_from_list=[]
        acc_to_list=[]
        account_payable = COA.objects.get(company_id=comp_id, account_subhead='Account Payables')

        for transaction in transaction_list:
               
            for account_transaction in [transaction[0]]:
                acc_to_list.append(account_transaction)
                if account_transaction is not None:
                    try:
                        #this Section is List Addded Charted Of account Updated                
                        account_list=MasterTransaction.objects.get(from_acc_name=account_transaction,L1detail_id=debitnote.dn_id)
                        account_list.credit=debitnote_data[transaction[1]]
                        account_list.debit=debitnote_data[transaction[1]]
                        account_list.save()   
                   
                    except MasterTransaction.DoesNotExist:
                        FROM_COA = COA.objects.get(company_id=comp_id,account_name=transaction[0])
                        dnmast = MasterTransaction.objects.create(
                        L1detail_id=debitnote_id.dn_id,
                        L1detailstbl_name='Debit Note',
                        main_module='Purchase',
                        module='Purchase',
                        sub_module='DebitNote',
                        transc_deatils='Debit Note Transaction',
                        banking_module_type='Debit Note',
                        journal_module_type='Debit Note',
                        trans_date=debitnote_data["dn_date"],
                        trans_status='Manually Added',
                        debit=debitnote_data[transaction[1]],
                        to_account=account_payable.coa_id,
                        to_acc_type=account_payable.account_type,
                        to_acc_head=account_payable.account_head,
                        to_acc_subhead=account_payable.account_subhead,
                        to_acc_name=account_payable.account_name,
                        credit=debitnote_data[transaction[1]],
                        from_account=FROM_COA.coa_id,
                        from_acc_type=FROM_COA.account_type,
                        from_acc_head=FROM_COA.account_head,
                        from_acc_subhead=FROM_COA.account_subhead,
                        from_acc_name=FROM_COA.account_name,
                        company_id=comp_id,
                        vendor_id=ven_id)
                        dnmast.save()
            
                      
        try:
            #This Section is Disscount will Be find to this code will Be Excuted
            try:
                discount_account=debitnote_data['discount_account']
                account_discount =COA.objects.get(company_id=comp_id, coa_id=discount_account)
                discount_acc_name=account_discount.account_name  
                item_discount_list=MasterTransaction.objects.get(to_acc_name=discount_acc_name,L1detail_id=debitnote.dn_id)
                print('discount list',item_discount_list)
                item_discount_list.credit=debitnote_data['discount']
                item_discount_list.debit=debitnote_data['discount']
                item_discount_list.save()
                print('discount Section is Updated Suessfully')
            except:
                pass    
        except MasterTransaction.DoesNotExist:
            if float(debitnote_data['discount'])>0:
                discount_account=debitnote_data['discount_account']
                TO_COA =COA.objects.get(company_id=comp_id, coa_id=discount_account)
                discount_acc_name=TO_COA.account_name   
                acc_from_list.append(discount_acc_name)
                FROM_COA =COA.objects.get(coa_id=account_payable.coa_id)
                dnmast = MasterTransaction.objects.create(
                    L1detail_id=debitnote_id.dn_id,
                    L1detailstbl_name='Debit Note',
                    main_module='Purchase',
                    module='Purchase',
                    sub_module='DebitNote',
                    transc_deatils='Debit Note Transaction',
                    banking_module_type='Debit Note',
                    journal_module_type='Debit Note',
                    trans_date=debitnote_data["dn_date"],
                    trans_status='Manually Added',
                    debit=debitnote_data['discount'],
                    to_account=TO_COA.coa_id,
                    to_acc_type=TO_COA.account_type,
                    to_acc_head=TO_COA.account_head,
                    to_acc_subhead=TO_COA.account_subhead,
                    to_acc_name=TO_COA.account_name,
                    credit=debitnote_data['discount'],
                    from_account=FROM_COA.coa_id,
                    from_acc_type=FROM_COA.account_type,
                    from_acc_head=FROM_COA.account_head,
                    from_acc_subhead=FROM_COA.account_subhead,
                    from_acc_name=FROM_COA.account_name,
                    company_id=comp_id,
                    vendor_id=ven_id)
                dnmast.save()
    #This Section is Item Transaction The Item transaction Can't Created Is only updated 
    #this only Chnage the Credit and debit Side values 
    #Other can;t Change



    
        #This Section is Item chart of account and amount group by section
        coa_amount_dict = {}       
        for debit_item in debitnote_data['debit_note_items']:
            if coa_amount_dict.get(debit_item['coa_id']) is None:
                coa_amount_dict[debit_item['coa_id']
                                ] = debit_item['amount']
            else:
                coa_amount_dict[debit_item['coa_id']
                                ] = coa_amount_dict[debit_item['coa_id']] + debit_item['amount']
            
            for coa_id, amount in coa_amount_dict.items():
              
                coa_mast=MasterTransaction.objects.filter(from_account=coa_id,L1detail_id=debitnote.dn_id)
                for coa in coa_mast:
                    
                    coa_acc=coa.from_acc_name
                   
                   
      
        trans_stock_list= Stock.objects.filter(ref_id=debitnote_id.dn_id).exclude(item_id__in=stock_item_list)
        print('Start The item Is ready to delete',trans_stock_list)
        for trans_stock in trans_stock_list:
            mast_stock=trans_stock.st_id
            transaction_stock= MasterTransaction.objects.filter(L1detail_id=debitnote_id.dn_id,L2detail_id=str(mast_stock)).delete()
            print('Deleted Stock Transaction item Name is ',transaction_stock)
        
        del_stock= Stock.objects.filter(ref_id=debitnote_id.dn_id).exclude(item_id__in=stock_item_list).delete()
        print('Ohhh Stock is deleted',del_stock)
        
     
        
      #this Section Is the Delete the Trnsaction Not Fined is List Mens Remove the Transaction
        #master_stock variable is the remaning of stock item in master transaction
        master_stock_list=[]
        master_stock= MasterTransaction.objects.filter(L1detail_id=debitnote_id.dn_id,L2detailstbl_name='Stock')
        for stock_trans_mast in master_stock:
            master_stock_list.append(stock_trans_mast.to_acc_name)
        print('acc toList Is here',acc_to_list)
        print('acc fromList Is here',acc_from_list)
        print('master_stock_list is herer',master_stock_list)
        to_and_from=acc_from_list+acc_to_list
        Both_List=to_and_from+master_stock_list
        print('to_and_From is herer',to_and_from)
        topics = MasterTransaction.objects.filter(L1detail_id=debitnote_id.dn_id,).exclude(to_acc_name__in=Both_List).exclude(from_acc_name__in=Both_List).delete()
        print('Both List Is here',Both_List)
        dn_item_list=DebitItem.objects.filter(dn_id=debitnote_id.dn_id,).exclude(item_id__in=stock_item_list).delete()

          
        serializer = DebitnoteSerializer(debitnote_id)  # browser
        return Response(serializer.data)
    
    
    
# Get search details by po serial number
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def getDNDetailsBydn_serial(request, dn_serial,company_id):
    
    limit = int(request.GET['limit'])
    offset = int(request.GET['offset'])
    dns = DebitNote.objects.filter(company_id=company_id, dn_serial__icontains=dn_serial)
    url = str(request.build_absolute_uri()).split("?")[0]
    response = {'next': url + f"?limit={limit}&offset={offset + limit}",
                'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
                "count": dns.count()}
    
    instance = dns[offset:offset + limit]
    serializer = ShortDebitNoteSerializer(instance, many=True)
    response['results'] =serializer.data
    return Response(response)


@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def getDNDetailsByvendor_name(request, company_id,vendor_name):
    limit = int(request.GET['limit'])
    offset = int(request.GET['offset'])
    dns = DebitNote.objects.filter(company_id=company_id, vendor_id__vendor_name__icontains=vendor_name)
    url = str(request.build_absolute_uri()).split("?")[0]
    response = {'next': url + f"?limit={limit}&offset={offset + limit}",
                'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
                "count": dns.count()}

    instance = dns[offset:offset + limit]
    serializer = ShortDebitNoteSerializer(instance, many=True)
    response['results'] = serializer.data
    return Response(response)