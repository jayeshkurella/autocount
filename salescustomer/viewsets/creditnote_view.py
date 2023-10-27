import imp
from operator import imod
import os
import json
# from turtle import pd
import uuid
from pathlib import Path
from io import BytesIO
import datetime
from rest_framework import viewsets,generics,mixins
from rest_framework.response import Response
from company.models import Company, Branch
from wsgiref.util import FileWrapper
from django.shortcuts import render
from django.http import HttpResponse, FileResponse
from django.template.loader import get_template
from django.views.generic import View
from rest_framework.decorators import api_view
from salescustomer.printing.generate_cn import generate_credit_note_pdf
from utility import render_to_pdf
from re import template
from xhtml2pdf import pisa
import pandas as pd

from salescustomer.models.Creditnote_model import CreditNote
from salescustomer.serializers.Creditnote_serializers import CreditNoteSerializer,ShortCreditNoteSerializer,JoinCreditNoteItemSerializer,CreditNoteonlyserializer
from company.serializers import CompanySerializer

from transaction.models import MasterTransaction
from transaction.serializers import MasterTransactionSerializer
from salescustomer.models.Credit_item_model import CreditItem
from salescustomer.serializers.Credit_item_serializers import CreditNoteItemSerializer,CnItemSerializer
from salescustomer.models.Tcs_model import TCS
from salescustomer.models.Invoice_model import Invoice
from salescustomer.models.Salescustomer_model import SalesCustomer
from item.models.item_model import Item
from item.models.stock_model import Stock
from coa.models import COA
from utility import save_attach_file
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import DjangoModelPermissions, IsAuthenticated
from rest_framework.decorators import api_view, permission_classes,authentication_classes
from salescustomer.models.So_model import SO
from salescustomer.serializers.Salescustomer_serializers import SalesCustomerSerializer
#Credit Note File Download Class Section
class CreditnoteFileDownloadListAPIView(generics.ListAPIView):
    
    def get(self, request, creditnote_id, format=None):
        queryset = CreditNote.objects.get(cn_id=creditnote_id)
        #Credit Note id Wise Featch The records
        if queryset.attach_file:
            #Geting the Attach File
            file_handle = queryset.attach_file.path
            if os.path.exists(file_handle):
                document = open(file_handle, 'rb')
                response = HttpResponse(FileWrapper(
                    document), content_type='application/msword')
                response['Content-Disposition'] = 'attachment; filename="%s"' % queryset.attach_file.name
                #File is Found 
                return response
            else:
                return HttpResponse("File Not Found")
        else:
            return HttpResponse("No File Found")


#######################################################

#Credit note Generating the PDF File
class CreditnoteGeneratePdf(View):
    def get(self, request, creditnote_id, *args, **kwargs):
        creditnote = CreditNote.objects.get(cn_id=creditnote_id)
        # Get The CreditNote By creditnote id
        # and Then Serialize the data
        serializer = CreditNoteSerializer(creditnote)
        print(serializer.data)
        # get the Company data In CreditNote (company_id) related
        print(creditnote.company_id.company_id)
        company = Company.objects.get(
            company_id=creditnote.company_id.company_id)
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
        # Add the Company and Creditnpte Data in Dictionary (Means Combine the data)
        context.update(dict(serializer.data))
        context.update(dict(company_serializer.data))
        html = template.render(context)

        return HttpResponse(html)


#####################
#credit note Pdf File Download
class CreditnoteDownloadPdf(View):
    def get(self, request, *args, **kwargs):
        # getting the template
        pdf_path = render_to_pdf('invoice.html')

        filename = "creditnote_%s.pdf" % ("12341231")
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




#Get ing the All The Credit Note data Featching
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def creditnoteDetail(request, pk):
    creditnote = CreditNote.objects.get(id=pk)
    serializer = CreditNoteSerializer(creditnote, many=False)
    return Response(serializer.data)

#Function Based Post
@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def creditnoteUpdate(request, pk):
    creditnote = CreditNote.objects.get(id=pk)
    serializer = CreditNoteSerializer(instance=creditnote, data=request.data)

    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data)


# getshortDetails
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def ShortCreditNoteDetails(request):
    cn = CreditNote.objects.all()
    serializer = ShortCreditNoteSerializer(cn, many=True)
    return Response(serializer.data)


# cnshortbycompanyid
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def cnshortbycompanyid(request, comp_id):
    
    # Get the 'limit' and 'offset' parameters from the query string
    limit = int(request.GET.get('limit', 10))  # Default limit is 10 if not provided
    offset = int(request.GET.get('offset', 0))  # Default offset is 0 if not provided

    # Build the response links for pagination
    url = str(request.build_absolute_uri()).split("?")[0]
    response = {
        'next': url + f"?limit={limit}&offset={offset + limit}",
        'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
        "count": CreditNote.objects.count()
    }

    # Get the company object by comp_id and apply pagination
    try:
        company = Company.objects.get(company_id=comp_id)
        cn = CreditNote.objects.filter(company_id=company).order_by('-created_date')[offset:offset + limit]
    except Company.DoesNotExist:
        return Response("Company not found.", status=404)

    # Serialize the items and return the paginated response
    response['results'] = ShortCreditNoteSerializer(cn, many=True).data
    return Response(response)
    
#Sales Credit Note refund



#All Journal Transaction View
#Credit note Journal Transaction data means Credit note related all the 
#transaction get in Master taransaction table
#
n_data=None
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def salescntransactionshortbycnid(self,form_id):
    form_mast = MasterTransaction.objects.filter(L3detail_id=form_id)
    df = pd.DataFrame(form_mast.values('to_acc_type', 'to_acc_head', 'to_acc_subhead','to_acc_name',
                        'from_acc_type', 'from_acc_subhead','from_acc_head','from_acc_name','debit', 'credit'))
    print(df)
    from_acc = df.groupby(['from_acc_type', 'from_acc_head', 'from_acc_subhead','from_acc_name',]).agg(
        {'credit': 'sum'}).reset_index()
    to_acc = df.groupby(['to_acc_type', 'to_acc_head', 'to_acc_subhead','to_acc_name',]).agg(
        { 'debit': 'sum'}).reset_index()
    from_acc = from_acc.rename(columns={
                                'from_acc_type': 'acc_type', 'from_acc_head': 'acc_head', 'from_acc_subhead': 'acc_subhead','from_acc_name':'account_name'}, inplace=False)
    to_acc = to_acc.rename(columns={
                            'to_acc_type': 'acc_type', 'to_acc_head': 'acc_head', 'to_acc_subhead': 'acc_subhead','to_acc_name':'account_name'}, inplace=False)


    df_accounts = pd.concat([from_acc, to_acc])
    response = json.loads(df_accounts.to_json(orient='records'))

    serializer = MasterTransactionSerializer(form_mast, many=True)
    n_data=serializer.data
    all_response = {
            # 'original_data': account_type_list,
            'form_data': n_data,
            'transaction': response,
        }
    return Response(all_response)





# credit note item and credit note join
class CreditNoteItemGenericAPIView(generics.GenericAPIView, mixins.ListModelMixin, mixins.RetrieveModelMixin):
    queryset = CreditNote.objects.all()
    serializer_class = JoinCreditNoteItemSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def get(self, request, pk=None):
        if pk:
            return_data = self.retrieve(request, pk).data
            return_data['attach_file'] = 'salescustomer/creditnotefile_download/{}/'.format(
                pk)
            return Response({
                'data': return_data
            })
        return self.list(request)




# API for Credit Note
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def creditnoteDetail(request, pk):
    creditnote = CreditNote.objects.get(id=pk)
    serializer = CreditNoteSerializer(creditnote, many=False)
    return Response(serializer.data)


@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def creditnoteUpdate(request, pk):
    creditnote = CreditNote.objects.get(id=pk)
    serializer = CreditNoteSerializer(instance=creditnote, data=request.data)

    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data)

# api to generate credit note pdf

@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def download_cn_data(request, comp_id, cn_id):
    # invoice = Invoice.objects.all().order_by('created_date')
    company = Company.objects.get(company_id=comp_id)
    inv = CreditNote.objects.get(cn_id=cn_id)
    cn = CreditNote.objects.filter(
        company_id=comp_id, cn_id=cn_id).order_by('created_date')
    #serializer = invoiceshortbycompanySerializer(invoice, many=True)
    serializers = JoinCreditNoteItemSerializer(cn, many=True)
    output_pdf=f"CN_{datetime.datetime.now().timestamp()}.pdf"
    generate_credit_note_pdf(data=serializers.data,output_path=os.path.join("media",output_pdf))
    if output_pdf:
        http = 'https' if request.is_secure() else 'http'
        pdf_url = f'{http}://{request.get_host()}/salescustomer/Downloadcn/{output_pdf}'
    else:
        pdf_url = 'File Not found'
     # give pdf url to download path
    response = pdf_url
# return Response(response)
    return Response(response)


def download_cn(request, file_name):
    file_path = f"media/{file_name}"
   # with codecs.open(file_path, 'r',encoding="utf8",errors='ignore') as f:

    response = FileResponse(open(file_path, 'rb'),as_attachment=True)
    # response = FileResponse(file_data, as_attachment=True,

    return response





#Credit Note Creation Section

class new3creditnoteitemsViewSet(viewsets.ModelViewSet):
    queryset = CreditItem.objects.all()
    serializer_class = CnItemSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def create(self, request, *args, **kwargs):
        print( " GETTING REQUEST ",request.data)
        creditnote_data_converte = request.data['data']

        print("#################################################")
        print("#################################################")
        #Credit Note Convert Str to Dict Code
        creditnote_data = json.loads(creditnote_data_converte)
        #creditnote_data = request.data['data']
        print("Converted Format is", type(creditnote_data))
      
        creditnote_file_data = request.FILES.get('attach_file')
        print("Credit Note_data", type(creditnote_file_data))

        print("creditnote_data", creditnote_data)

        # branch_id=creditnote_data["branch_id"]
        # if branch_id is not None:
        #     branch_id=Branch.objects.get(branch_id=branch_id)
        try:    
            tcs_id = creditnote_data["tcs_id"]
            if tcs_id is not None:
                tcs_id = TCS.objects.get(tcs_id=tcs_id)
        except KeyError:
            tcs_id=None
        
        invoice_id=creditnote_data.get("invoice_id")
        if invoice_id is not None:
            invoice_id=Invoice.objects.get(invoice_id=invoice_id)
            
            
        inv_serial=invoice_id.invoice_serial
        
        credit_note_items = creditnote_data["credit_note_items"]
        comp_id = Company.objects.get(company_id=creditnote_data["company_id"])
        # employee_id = Employee.objects.get(emp_id=creditnote_data["emp_id"])
        cust_id = SalesCustomer.objects.get(
            customer_id=creditnote_data["customer_id"])
        
        
      
        
        #creating the  credit note  and Save the Credit Note in salescustomer_creditnote table 
        # Credit Note fields
        creditnote_id = CreditNote.objects.create(cn_ref_no=creditnote_data["cn_ref_no"],
                                                  cn_date=creditnote_data["cn_date"],
                                                  cn_status=creditnote_data["cn_status"],
                                                  cn_serial=creditnote_data["cn_serial"],
                                                  invoice_serial=inv_serial,
                                                  invoice_id=invoice_id,
                                                  is_cn_generated=creditnote_data["is_cn_generated"],
                                                  customer_note=creditnote_data["customer_note"],
                                                  discount=creditnote_data["discount"],
                                                  reason=creditnote_data["reason"],
                                                  entered_discount=creditnote_data["entered_discount"],
                                                  entered_shipping_charges=creditnote_data[
                                                      "entered_shipping_charges"],
                                                  shipping_charges=creditnote_data["shipping_charges"],
                                                  shipping_tax_name=creditnote_data["shipping_tax_name"],
                                                  shipping_tax_rate=creditnote_data["shipping_tax_rate"],
                                                  subject=creditnote_data["subject"],
                                                  supply_place=creditnote_data["supply_place"],
                                                  terms_condition=creditnote_data["terms_condition"],
                                                  total_gst=creditnote_data["total_gst"],
                                                  tcs_amount=creditnote_data["tcs_amount"],
                                                  sub_total=creditnote_data["sub_total"],
                                                  balance_amount=creditnote_data["total"],
                                                  total=creditnote_data["total"],
                                                  cgst_total=creditnote_data['cgst_total'],
                                                  sgst_total=creditnote_data['sgst_total'],
                                                  igst_total=creditnote_data['igst_total'],
                                                 
                                                  
                                                  attach_file=creditnote_file_data,
                                                  company_id=comp_id,
                                                  tcs_id=tcs_id,
                                                  # branch_id = branch_id,
                                                  # payment_id = pay_id,
                                                  
                                                  customer_id=cust_id)

        creditnote_id.save()
        
        if creditnote_id. is_converted == True:
            print("*********************",creditnote_id. is_converted)
        
          #  Assign the relevant fields from the estimate object to the sales order object:            
            creditnote_id.From_convt_id=creditnote_data['convt_id']
            creditnote_id.From_convt_ref_no=creditnote_data['convt_ref_no']
            creditnote_id.From_convt_serial=creditnote_data['convt_serial']
            creditnote_id.From_is_converted=creditnote_data["is_converted"]
            print("////////////////////////////////////////",creditnote_id.From_is_converted)
            creditnote_id.From_convt_type=creditnote_data['convt_type']
            creditnote_id.save() 
        
            print("OHHHHHHHHHHHHHHHHH")
            
            
            print("OHHHHHHHHHHHHHHHHH")
            
           # salesorder_id.save()   
            #get estimate by converted id 
            sales_o= SO.objects.get(so_id=creditnote_data['convt_id'])
            print("sales order Object is Here ",creditnote_data.From_convt_id)
            if sales_o.To_is_converted==False:
                sales_o.To_convt_id=creditnote_data.From_convt_id
                sales_o.To_convt_ref_no=creditnote_data.From_convt_ref_no
                sales_o.To_convt_serial=creditnote_data.From_convt_serial
                sales_o.To_is_converted=creditnote_data.From_is_converted
                sales_o.To_convt_type=creditnote_data.From_convt_type
                sales_o.save()
            else:
                return Response("This Estimate Already Converted")
        #Attached Filed Coe Saving 
        if creditnote_file_data is not None:
            file_ext = os.path.splitext(creditnote_file_data.name)[1]
            new_file_path = f'media/CreditNote_{creditnote_id.cn_id}{file_ext}'
            pth=save_attach_file(creditnote_file_data,new_file_path)
            creditnote_id.attach_file = pth
            creditnote_id.save()

        account_receivable = COA.objects.get(
            company_id=comp_id, account_subhead="Account Receivables")
        #Credit note Item Data Store in Credit Note Items Table
        for item in creditnote_data["credit_note_items"]:
            new_credit_note_items = CreditItem.objects.create(cn_id=creditnote_id,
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
                                                              cgst_amount=item['cgst_amount'],
                                                              sgst_amount=item['sgst_amount'],
                                                              igst_amount=item['igst_amount'],
                                                              amount=item["amount"])

            new_credit_note_items.save()
            
            
            print(new_credit_note_items)
            #This Section is Stock Main Section 
            #All The Value Save In Stock Table Section
            #The Sales Stock Value To Be Decrease means Stock Out field be updated
            item_value=Item.objects.get(item_id=item["item_id"])
            items_inventory=creditnote_data.get('credit_note_items')
            track_inventory=items_inventory[0].get('selected_item_name',{}).get('track_inventory')
            print('inventory',track_inventory)
    
            item_value=Item.objects.get(item_id=item["item_id"])
            print('Item is herer',item_value)
            
            #Stock Inventory Management    
            if track_inventory==True:
                
               
                try:
                    current_assets_last_stock=Stock.objects.filter(item_id=item_value.item_id).latest('created_date')
                    current_stock_amount=current_assets_last_stock.amount
                    
                    current_invoice_rate=Stock.objects.filter(item_id=item_value.item_id,formname='Invoice').latest('created_date')
                    stock_invoice_rate=current_invoice_rate.rate
                except Stock.DoesNotExist:
                    stock_invoice_rate=0
                    current_invoice_rate=0
                    current_stock_amount=0
                   
                    stk_in=Stock.objects.filter(item_id=item["item_id"]).exclude(stock_in=0).order_by('created_date')
                    stk_out=Stock.objects.filter(item_id=item["item_id"]).exclude(stock_out=0).order_by('created_date')        
                    stock_int_items = stk_in
                    
                print("Stock Invoice rate@@@@@@",stock_invoice_rate)
                stock_items=Stock.objects.create(
                    item_id=item['item_id'],
                    item_name=item["item_name"],
                    stock_in=item["quantity"],
                    amount=current_stock_amount+(item["quantity"] * item["rate"]),
                    rate= stock_invoice_rate,
                    quantity=item["quantity"],
                    #stock_on_hand=current_stock_on_hand+item["quantity"],
                    ref_id=creditnote_id.cn_id,
                    ref_tblname='CreditNote',
                    module='Sales',
                    formname='Credit Note',
                    stage='Add Stages',
                    date=creditnote_data["cn_date"],               
                    company_id=comp_id)

                
                
                
        #This Section Is Stock Journal Transaction 
        #Stock Charetd Account name is Inventory Assets
        #item select time has three chart of account must be
        #Sales Account,Purchase Account ,Inventory Accounts
        
                cr_item=creditnote_data.get('credit_note_items')
                purchase_account=cr_item[0].get('selected_item_name').get('purchase_account')
                inventory_account=cr_item[0].get('selected_item_name').get('inventory_account')
                if purchase_account is not None:           
                    FROM_COA = COA.objects.get(company_id=comp_id,coa_id=purchase_account)
                else:
                    print("No Chart of Account Found")
                if inventory_account is not None:
                    TO_COA=COA.objects.get(company_id=comp_id,coa_id=inventory_account)
                else:
                    print("No Chart of Account Found")

                #TO_COA = COA.objects.get(company_id=comp_id,account_name='Inventory Assets')
                print('item rate',stock_items.rate)
                print('item quantity',stock_items.quantity)
                stkmast = MasterTransaction.objects.create(
                    L1detail_id=creditnote_id.cn_id,
                    L1detailstbl_name='CreditNote',
                    L2detail_id=stock_items.st_id,
                    L2detailstbl_name='Stock',
                    main_module='Sales',
                    module='CreditNote',
                    sub_module='CreditNote',
                    transc_deatils='CreditNote',
                    banking_module_type='CreditNote',
                    journal_module_type='CreditNote',
                    trans_date=creditnote_data["cn_date"],
                    trans_status='Manually Added',
                    debit=stock_items.rate*stock_items.quantity,
                    to_account=TO_COA.coa_id,
                    to_acc_type=TO_COA.account_type,
                    to_acc_head=TO_COA.account_head,
                    to_acc_subhead=TO_COA.account_subhead,
                    to_acc_name=TO_COA.account_name,
                    credit=stock_items.rate*stock_items.quantity,
                    from_account=FROM_COA.coa_id,
                    from_acc_type=FROM_COA.account_type,
                    from_acc_head=FROM_COA.account_head,
                    from_acc_subhead=FROM_COA.account_subhead,
                    from_acc_name=FROM_COA.account_name,
                    company_id=comp_id,
                    customer_id=cust_id)
                stkmast.save()
        
            
            
            
        # 0%GST and 0%IGST Calculation
        #The User are Select the 0% Tax The value be Store in table is 0
        #creditnote_data is dictionary .to get the dictionary credit_note_items 
        # Zero_tax=creditnote_data
        # TAX_name=Zero_tax['credit_note_items'][0]
        # GST_TAX=None
        # GST_TAX=TAX_name['selected_tax_name']
        
        # if GST_TAX is not None:
        #     GST_TAX=TAX_name['selected_tax_name']['tax_name']
        # else:
        #     pass
        
        #Zero_tax=creditnote_data the abbove code is commented by varsha
        # bacause facing the error of conversion that tax name must be integers.
        
        Zero_tax=creditnote_data.get('credit_note_items')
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
        
        
         # User Can the Send the data in request the this data added in this empty list and 
        #this list can perform the operation 
        # all the values are not equal to zero the added the list
        #list added item to add the master transaction table
        #chnges of this transaction debit credit and to from account
        transaction_list = []
        if float(creditnote_data['tcs_amount'])>0:
            transaction_list.append(["TCS Payable","tcs_amount"])
        if float(creditnote_data['shipping_charges'])>0:
            transaction_list.append(["Shipping Charges","shipping_charges"])
        if float(creditnote_data['cgst_total'])>0 or Both_Tax:
            transaction_list.append(["Output CGST", "cgst_total"],)
        if float(creditnote_data['sgst_total'])>0 or Both_Tax:
            transaction_list.append(["Output SGST", "sgst_total"])
        if float(creditnote_data['igst_total']) >0 or IGST_0:
            transaction_list.append(["Output IGST", "igst_total"],)
        for transaction in transaction_list:
            print(transaction)
            #List of index 0 is get the Account name
            TO_COA = COA.objects.get(company_id=comp_id,account_name=transaction[0])
            cnmast = MasterTransaction.objects.create(
                L1detail_id=creditnote_id.cn_id,
                L1detailstbl_name='Credit Note',
                main_module='Sales',
                module='Sales',
                sub_module='Credit Note',
                transc_deatils='Credit Note',
                banking_module_type='Credit Note',
                journal_module_type='Credit Note',
                trans_date=creditnote_data["cn_date"],
                trans_status='Manually added',
                debit=creditnote_data[transaction[1]],
                to_account=TO_COA.coa_id,
                to_acc_type=TO_COA.account_type,
                to_acc_head=TO_COA.account_head,
                to_acc_subhead=TO_COA.account_subhead,
                to_acc_name=TO_COA.account_name,
                credit=creditnote_data[transaction[1]],
                from_account=account_receivable.coa_id,
                from_acc_type=account_receivable.account_type,
                from_acc_head=account_receivable.account_head,
                from_acc_subhead=account_receivable.account_subhead,
                from_acc_name=account_receivable.account_name,
                company_id=comp_id,
                customer_id=cust_id)
            cnmast.save()

        # Group By credit note item
        #Multiple item Send the request Group the coa_id 
        # Invoice item Transaction Changes is the Sum of all Item
        #All The Transaction Sum is Store Credit and Debit Side
        coa_amount_dict = {}
        print('@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@',type(credit_note_items))
        for cn_item in credit_note_items:

            print("NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN")
            print(type(cn_item))
            if coa_amount_dict.get(cn_item['coa_id']) is None:
                coa_amount_dict[cn_item['coa_id']
                                ] = cn_item['amount']
            else:
                coa_amount_dict[cn_item['coa_id']
                                ] = coa_amount_dict[cn_item['coa_id']] + cn_item['amount']

        print('''''''',coa_amount_dict)
        # Group BY coa_id and sum of all item values
        for coa_id, amount in coa_amount_dict.items():
            
            TO_COA = COA.objects.get(coa_id=coa_id)
            cnmast = MasterTransaction.objects.create(
                L1detail_id=creditnote_id.cn_id,
                L1detailstbl_name='Credit Note',
                main_module='Sales',
                module='Sales',
                sub_module='Credit Note',
                transc_deatils='Credit Note',
                banking_module_type='Credit Note',
                journal_module_type='Credit Note',
                trans_date=creditnote_data["cn_date"],
                trans_status='Manually added',
                debit=amount,
                to_account=TO_COA.coa_id,
                to_acc_type=TO_COA.account_type,
                to_acc_head=TO_COA.account_head,
                to_acc_subhead=TO_COA.account_subhead,
                to_acc_name=TO_COA.account_name,
                credit=amount,
                from_account=account_receivable.coa_id,
                from_acc_type=account_receivable.account_type,
                from_acc_head=account_receivable.account_head,
                from_acc_subhead=account_receivable.account_subhead,
                from_acc_name=account_receivable.account_name,
                company_id=comp_id,
                customer_id=cust_id)
            cnmast.save()

        #credit note Transaction Discount is Valid to excute this Code
        if creditnote_data['discount']!=0:  
            TO_COA = COA.objects.get(company_id=comp_id, account_subhead="Account Receivables")
            account_receivable = COA.objects.get(company_id=comp_id, account_name="Discount")
            cnmast = MasterTransaction.objects.create(
                L1detail_id=creditnote_id.cn_id,
                L1detailstbl_name='Credit Note',
                main_module='Sales',
                module='Sales',
                sub_module='Credit Note',
                transc_deatils='Credit Note',
                banking_module_type='Credit Note',
                journal_module_type='Credit Note',
                trans_date=creditnote_data["cn_date"],
                trans_status='Manually added',
                debit=creditnote_data['discount'],
                to_account=TO_COA.coa_id,
                to_acc_type=TO_COA.account_type,
                to_acc_head=TO_COA.account_head,
                to_acc_subhead=TO_COA.account_subhead,
                to_acc_name=TO_COA.account_name,
                credit=creditnote_data['discount'],
                from_account=account_receivable.coa_id,
                from_acc_type=account_receivable.account_type,
                from_acc_head=account_receivable.account_head,
                from_acc_subhead=account_receivable.account_subhead,
                from_acc_name=account_receivable.account_name,
                company_id=comp_id,
                customer_id=cust_id)
            cnmast.save()

        serializer = CreditNoteItemSerializer(new_credit_note_items)
        return Response(serializer.data)
        



#Pagination Of Credit Note data in extracting Pages
@api_view(['GET'])
def getShortPeginatedCreditNoteDetails(request):
    
    limit = int(request.GET['limit'])
    offset = int(request.GET['offset'])
    
    url = str(request.build_absolute_uri()).split("?")[0]
    response = {'next': url + f"?limit={limit}&offset={offset + limit}",
                'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
                "count": CreditNote.objects.count()}

    queryset = CreditNote.objects.all()[offset:offset + limit]
    serializer = ShortCreditNoteSerializer(queryset, many=True)

    response['results'] = ShortCreditNoteSerializer(queryset, many=True).data
    return Response(response)








#Cr edit Note Update Section

class CreditNoteUpdate3ViewSet(viewsets.ModelViewSet):
    queryset = CreditNote.objects.all()
    serializer_class = CreditNoteSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def update(self, request, pk, *args, **kwargs):
            #dxfxfddfc
        creditnote_data=request.data
        creditnote = CreditNote.objects.get(cn_id=pk)
        
        comp_id = Company.objects.get(company_id=creditnote_data["company_id"])
        cust_id = SalesCustomer.objects.get(
            customer_id=creditnote_data["customer_id"])
        
        #account receivable varibale are declaret the chart of account of to side from item and taxation Section 
        #and Discount time this chartof Account is From Side
        account_receivable = COA.objects.get(company_id=comp_id, account_subhead="Account Receivables")
        print('DATA IS Here',creditnote_data['credit_note_items'])
        # Invoice Item Looping
        for cn_item_data in creditnote_data['credit_note_items']:
           # Item are find Out Section
            
            try:
                try:
                    cn_item = CreditItem.objects.get(item_id=cn_item_data['item_id'],cn_id=creditnote.cn_id)
                    
                except KeyError:
                    cn_item=None
                    
                  
                                
            except CreditItem.DoesNotExist:
                cn_item=None
            
            # Invoice Item Are Find the update this Code Section   
            if cn_item is not None:
                item_serializer=CreditNoteItemSerializer(cn_item,data=cn_item_data)
                if item_serializer.is_valid():
                    item_serializer.save()
                   
            else:
                try:
                    # Get The Chart Of Account and item Id Of the Item Related
                    coa=COA.objects.get(coa_id=cn_item_data["coa_id"])
                    item=Item.objects.get(item_id=cn_item_data["item_id"])
                except KeyError:
                    coa=None
                    item=None
                
                try:
                    #Item Does Not Exist Of Invoice item To Creating The Invoice Item Section
                    new_credit_note_items = CreditItem.objects.create(cn_id=creditnote,
                                                              item_id=Item.objects.get(
                                                                  item_id=cn_item_data["item_id"]),
                                                              coa_id=COA.objects.get(
                                                                  coa_id=cn_item_data["coa_id"]),
                                                              item_name=cn_item_data["item_name"],
                                                              rate=cn_item_data["rate"],
                                                              quantity=cn_item_data["quantity"],
                                                              tax_rate=cn_item_data["tax_rate"],
                                                              tax_name=cn_item_data["tax_name"],
                                                              tax_type=cn_item_data["tax_type"],
                                                              taxamount=cn_item_data["taxamount"],
                                                              cgst_amount=cn_item_data['cgst_amount'],
                                                              sgst_amount=cn_item_data['sgst_amount'],
                                                              igst_amount=cn_item_data['igst_amount'],
                                                              amount=cn_item_data["amount"])

                    new_credit_note_items.save()
                        
                except KeyError:
                    pass                 
                
                    
                
            
        #this Section Is Invoice Data Update Serializer Through
        print('OHHHH',creditnote_data['discount'])
        serializer = CreditNoteSerializer(creditnote, data=creditnote_data)

        if serializer.is_valid():
            creditnote_id=serializer.save()
            
            # return Response({"data":serializer.data})
        else:
            
             return Response(serializer.errors, status=400)
        
        
        stock_item_list=[]
        stock_transactiom_item_list=[]
        account_payable = COA.objects.get(company_id=comp_id, account_subhead='Account Payables')
        
        for cn_item_stock in creditnote_data['credit_note_items']:
            print('For Loop Is Excuted')
            stock_item_list.append(cn_item_stock['item_id'])
            try: 
                
                stock_item=Stock.objects.get(item_id=cn_item_stock['item_id'],ref_id=creditnote_id.cn_id)
           
                print('okk')     
                item_value=Item.objects.get(item_id=cn_item_stock["item_id"])
                current_assets_last_stock=Stock.objects.filter(item_id=item_value.item_id).latest('created_date')
            
                print("updating stock", cn_item_stock['quantity'], cn_item_stock['item_id'])
                stock_item.stock_in=float(cn_item_stock['quantity'])
                stock_item.rate=float(current_assets_last_stock.rate)
                stock_item.amount=float(current_assets_last_stock.rate)*float(cn_item_stock['quantity'])
                stock_item.quantity=float(cn_item_stock['quantity'])
                stock_item.save()
                stock_transactiom_item_list.append(stock_item)
                stock_mast=MasterTransaction.objects.get(L2detail_id=stock_item.st_id,L1detail_id=creditnote_id.cn_id)
                print('@',stock_item.rate)
                print('$',stock_item.quantity)
                stock_mast.debit=int(stock_item.rate)*stock_item.quantity,
                stock_mast.credit=int(stock_item.rate)*stock_item.quantity,
                print('Updateing Sucessfully')
            except Stock.DoesNotExist:
        
                item_value=Item.objects.get(item_id=cn_item_stock["item_id"])
                items_inventory=creditnote_data.get('credit_note_items')
                track_inventory=items_inventory[0].get('selected_item_name',{}).get('track_inventory')
                print('inventory',track_inventory)
        
                item_value=Item.objects.get(item_id=cn_item_stock["item_id"])
                print('Item is herer',item_value)
                
                    
                if track_inventory==True:
                    
                    current_invoice_rate=Stock.objects.filter(item_id=item_value.item_id,formname='Invoice').latest('created_date')
                    stock_invoice_rate=current_invoice_rate.rate
                    try:
                        current_assets_last_stock=Stock.objects.filter(item_id=item_value.item_id).latest('created_date')
                        current_stock_amount=current_assets_last_stock.amount
                        
                        
                    except Stock.DoesNotExist:
                        current_stock_amount=0
                        
                        stk_in=Stock.objects.filter(item_id=cn_item_stock["item_id"]).exclude(stock_in=0).order_by('created_date')
                        stk_out=Stock.objects.filter(item_id=cn_item_stock["item_id"]).exclude(stock_out=0).order_by('created_date')        
                        stock_int_items = stk_in
                        
                    print("Stock Invoice rate@@@@@@",stock_invoice_rate)
                    stock_items=Stock.objects.create(
                        item_id=cn_item_stock['item_id'],
                        item_name=cn_item_stock["item_name"],
                        stock_in=cn_item_stock["quantity"],
                        amount=current_stock_amount+(cn_item_stock["quantity"] * cn_item_stock["rate"]),
                        rate= stock_invoice_rate,
                        quantity=cn_item_stock["quantity"],
                        #stock_on_hand=current_stock_on_hand+cn_item_stock["quantity"],
                        ref_id=creditnote_id.cn_id,
                        ref_tblname='CreditNote',
                        module='Sales',
                        formname='Credit Note',
                        stage='Add Stages',
                        date=creditnote_data["cn_date"],               
                        company_id=comp_id)

                    
                    
                    
            #This Section Is Stock Journal Transaction 
            #Stock Charetd Account name is Inventory Assets
            #item select time has three chart of account must be
            #Sales Account,Purchase Account ,Inventory Accounts
            
                    cr_item=creditnote_data.get('credit_note_items')
                    purchase_account=cr_item[0].get('selected_item_name').get('purchase_account')
                    inventory_account=cr_item[0].get('selected_item_name').get('inventory_account')
                    if purchase_account is not None:           
                        FROM_COA = COA.objects.get(company_id=comp_id,coa_id=purchase_account)
                    else:
                        print("No Chart of Account Found")
                    if inventory_account is not None:
                        TO_COA=COA.objects.get(company_id=comp_id,coa_id=inventory_account)
                    else:
                        print("No Chart of Account Found")

                    #TO_COA = COA.objects.get(company_id=comp_id,account_name='Inventory Assets')
                    print('item rate',stock_items.rate)
                    print('item quantity',stock_items.quantity)
                    stkmast = MasterTransaction.objects.create(
                        L1detail_id=creditnote_id.cn_id,
                        L1detailstbl_name='CreditNote',
                        L2detail_id=stock_items.st_id,
                        L2detailstbl_name='Stock',
                        main_module='Sales',
                        module='CreditNote',
                        sub_module='CreditNote',
                        transc_deatils='CreditNote',
                        banking_module_type='CreditNote',
                        journal_module_type='CreditNote',
                        trans_date=creditnote_data["cn_date"],
                        trans_status='Manually Added',
                        debit=stock_items.rate*stock_items.quantity,
                        to_account=TO_COA.coa_id,
                        to_acc_type=TO_COA.account_type,
                        to_acc_head=TO_COA.account_head,
                        to_acc_subhead=TO_COA.account_subhead,
                        to_acc_name=TO_COA.account_name,
                        credit=stock_items.rate*stock_items.quantity,
                        from_account=FROM_COA.coa_id,
                        from_acc_type=FROM_COA.account_type,
                        from_acc_head=FROM_COA.account_head,
                        from_acc_subhead=FROM_COA.account_subhead,
                        from_acc_name=FROM_COA.account_name,
                        company_id=comp_id,
                        customer_id=cust_id)
                    stkmast.save()
            
        print('Stock Item List is Here',stock_item_list)
        Zero_tax=creditnote_data.get('credit_note_item')
        GST_TAX=None
        GST_TAX=Zero_tax
        if GST_TAX is not None: 
            if GST_TAX==Zero_tax.get('selected_tax_name') is not None:
                GST_TAX=Zero_tax.get('selected_tax_name',{}).get('tax_name')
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
        
        
            
        transaction_list = []
        if float(creditnote_data['tcs_amount'])>0:
            transaction_list.append(["TCS Payable","tcs_amount"])
        if float(creditnote_data['shipping_charges'])>0:
            transaction_list.append(["Shipping Charges","shipping_charges"])
        if float(creditnote_data['cgst_total'])>0 or Both_Tax:
            transaction_list.append(["Output CGST", "cgst_total"],)
        if float(creditnote_data['sgst_total'])>0 or Both_Tax:
            transaction_list.append(["Output SGST", "sgst_total"])
        if float(creditnote_data['igst_total']) >0 or IGST_0:
            transaction_list.append(["Output IGST", "igst_total"],)
        acc_from_list=[]
        acc_to_list=[]
        #Looping the Added Transaction List Chrat of Account 
        # and this Credit and debit value 
        #this list type is list of list eg: [[Chart of account ,invoicedata[igst_total]]]
        for transaction in transaction_list:
            
            for account_transaction in [transaction[0]]:
                acc_from_list.append(account_transaction)
                if account_transaction is not None:
                    try:
                        #this Section is List Addded Charted Of account Updated                
                        account_list=MasterTransaction.objects.get(from_acc_name=account_transaction,L1detail_id=creditnote_id.cn_id)
                        account_list.credit=creditnote_data[transaction[1]]
                        account_list.debit=creditnote_data[transaction[1]]
                        account_list.save()
                       
                        
                    except MasterTransaction.DoesNotExist:
                        #List Are Addded New Chart of Account this Code Will be ecxecuted 
                        #Menas New transaction Are Created in Master Transaction Section
                            
                       
                        account_receivable = COA.objects.get(company_id=comp_id, account_subhead="Account Receivables")
                        TO_COA = COA.objects.get(company_id=comp_id,account_name=transaction[0])
                        cnmast = MasterTransaction.objects.create(
                            L1detail_id=creditnote_id.cn_id,
                            L1detailstbl_name='Credit Note',
                            main_module='Sales',
                            module='Sales',
                            sub_module='Credit Note',
                            transc_deatils='Credit Note',
                            banking_module_type='Credit Note',
                            journal_module_type='Credit Note',
                            trans_date=creditnote_data["cn_date"],
                            trans_status='Manually added',
                            debit=creditnote_data[transaction[1]],
                            to_account=TO_COA.coa_id,
                            to_acc_type=TO_COA.account_type,
                            to_acc_head=TO_COA.account_head,
                            to_acc_subhead=TO_COA.account_subhead,
                            to_acc_name=TO_COA.account_name,
                            credit=creditnote_data[transaction[1]],
                            from_account=account_receivable.coa_id,
                            from_acc_type=account_receivable.account_type,
                            from_acc_head=account_receivable.account_head,
                            from_acc_subhead=account_receivable.account_subhead,
                            from_acc_name=account_receivable.account_name,
                            company_id=comp_id,
                            customer_id=cust_id)
            cnmast.save()
           
        try:
            #This Section is Disscount will Be find to this code will Be Excuted
            item_discount_list=MasterTransaction.objects.get(to_acc_name='Discount',L1detail_id=creditnote_id.cn_id)
        
            item_discount_list.credit=creditnote_data['discount']
            item_discount_list.debit=creditnote_data['discount']
            item_discount_list.save()
            
        # This Section List are addded the Disscount Create mastertransaction new entry    
        except MasterTransaction.DoesNotExist:
            print('QQQQ Discount',creditnote_data['discount'])
            if float(creditnote_data['discount'])>0:
                acc_to_list.append('Discount') 
                TO_COA = COA.objects.get(company_id=comp_id, account_subhead="Account Receivables")
                account_receivable = COA.objects.get(company_id=comp_id, account_name="Discount")
                cnmast = MasterTransaction.objects.create(
                L1detail_id=creditnote_id.cn_id,
                L1detailstbl_name='Credit Note',
                main_module='Sales',
                module='Sales',
                sub_module='Credit Note',
                transc_deatils='Credit Note',
                banking_module_type='Credit Note',
                journal_module_type='Credit Note',
                trans_date=creditnote_data["cn_date"],
                trans_status='Manually added',
                debit=creditnote_data['discount'],
                to_account=TO_COA.coa_id,
                to_acc_type=TO_COA.account_type,
                to_acc_head=TO_COA.account_head,
                to_acc_subhead=TO_COA.account_subhead,
                to_acc_name=TO_COA.account_name,
                credit=creditnote_data['discount'],
                from_account=account_receivable.coa_id,
                from_acc_type=account_receivable.account_type,
                from_acc_head=account_receivable.account_head,
                from_acc_subhead=account_receivable.account_subhead,
                from_acc_name=account_receivable.account_name,
                company_id=comp_id,
                customer_id=cust_id)
                cnmast.save()                    
            

        
        
        #This Section is Item chart of account and amount group by section
        coa_amount_dict = {}       
        for creditnote_items in creditnote_data['credit_note_items']:
            if coa_amount_dict.get(creditnote_items['coa_id']) is None:
                coa_amount_dict[creditnote_items['coa_id']
                                ] = creditnote_items['amount']
            else:
                coa_amount_dict[creditnote_items['coa_id']
                                ] = coa_amount_dict[creditnote_items['coa_id']] + creditnote_items['amount']
            
            for coa_id, amount in coa_amount_dict.items():
                print('status ok',coa_id)
                coa_mast=MasterTransaction.objects.filter(to_account=coa_id,L1detail_id=creditnote_id.cn_id)
                print('Status All Ok')
                for coa in coa_mast:
                    
                    coa_acc=coa.to_acc_name
                   
                   
        #this Section Is Mastertransction item related 
        item_transaction_list = [coa_acc]
        acc_from_list.append(coa_acc)
        
        for item_transaction in item_transaction_list:
                      
            item_account_list=MasterTransaction.objects.get(to_acc_name=item_transaction,L1detail_id=creditnote_id.cn_id)
            item_account_list.credit=amount
            item_account_list.debit=amount
            item_account_list.save()
        
        
        print('To_Acc_list is Here',acc_to_list)
        print('From Acc_list is Here',acc_from_list)
        print('Stock Transaction list',stock_transactiom_item_list)
        trans_stock_list= Stock.objects.filter(ref_id=creditnote_id.cn_id).exclude(item_id__in=stock_item_list)
        for trans_stock in trans_stock_list:
            mast_stock=trans_stock.st_id
            transaction_stock= MasterTransaction.objects.filter(L1detail_id=creditnote_id.cn_id,L2detail_id=str(mast_stock)).delete()
            print('KKKK++++',transaction_stock)
        
        del_stock= Stock.objects.filter(ref_id=creditnote_id.cn_id).exclude(item_id__in=stock_item_list).delete()
        
        master_stock_list=[]
        master_stock= MasterTransaction.objects.filter(L1detail_id=creditnote_id.cn_id,L2detailstbl_name='Stock')
        for stock_trans_mast in master_stock:
            master_stock_list.append(stock_trans_mast.from_acc_name)
        print('@@@@@@@@@@@@@@@@@@@@',acc_to_list)
        to_and_from=acc_from_list+acc_to_list
        Both_List=to_and_from+master_stock_list
       
        topics = MasterTransaction.objects.filter(L1detail_id=creditnote_id.cn_id).exclude(from_acc_name__in=Both_List).exclude(to_acc_name__in=Both_List).delete()
        print('Both List Is here',Both_List)        
        cn_item_list= CreditItem.objects.filter(cn_id=creditnote_id.cn_id).exclude(item_id__in=stock_item_list).delete()
        print('cn_item_list is here',cn_item_list)
        
        
      
        serializer = CreditNoteonlyserializer(creditnote_id)    
        return Response(serializer.data) 
        
# Get Credit Note details by Credit note serial number  
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def getCNDetailsByCN_number(request, cn_serial):
    
    limit = int(request.GET['limit'])
    offset = int(request.GET['offset'])
    
    url = str(request.build_absolute_uri()).split("?")[0]
    response = {'next': url + f"?limit={limit}&offset={offset + limit}",
                'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
                "count": CreditNote.objects.count()}
    
    instance = CreditNote.objects.filter(cn_serial__icontains=cn_serial)[offset:offset + limit]
    serializer = CreditNoteSerializer(instance, many=True)
    
    response['results'] = CreditNoteSerializer(instance, many=True).data
    return Response(response)




#getitemshortbycompanyid
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def getCNshortbyCustomer_name(request,customer_name):   
    
    limit = int(request.GET['limit'])
    offset = int(request.GET['offset'])
    
    url = str(request.build_absolute_uri()).split("?")[0]
    response = {'next': url + f"?limit={limit}&offset={offset + limit}",
                'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
                "count": SalesCustomer.objects.count()}
    
    instance = SalesCustomer.objects.filter(customer_name__icontains=customer_name)[offset:offset + limit]
    
    serializer = SalesCustomerSerializer(instance, many=True)
   # return Response(serializer.data)

    if serializer.data:
        customer_id = serializer.data[0].get('customer_id')
        print("Estimate data is **********************", customer_id)
        coa = CreditNote.objects.filter(customer_id=customer_id)
    else:
        # Handle the case where there are no instances in the list
        coa = None  # You may want to handle this differently based on your use case
    serializer = CreditNoteSerializer(coa, many=True)
    
    response['results'] = CreditNoteSerializer(coa, many=True).data
    return Response(response)
