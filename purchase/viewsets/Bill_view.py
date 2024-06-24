import json
import os
import pandas as pd
import datetime
from pathlib import Path
from wsgiref.util import FileWrapper
from utility import save_attach_file
from django.template.loader import get_template
from django.views.generic import View
from django.http import HttpResponse, FileResponse

from rest_framework.response import Response
from rest_framework import viewsets, generics, mixins
from rest_framework.decorators import api_view
from purchase.models.Bill_model import Bill
from company.models import Company,Company_Year,Branch
from company.serializers import CompanySerializer
from purchase.serializers.Bill_serializers import BillItemSerializer,BillSerializer,JoinBillAndBillItemSerializer,billbyvendorSerializer,ForPaginationJoinBillAndBillItemSerializer

from purchase.models.Vendor_model import Vendor
from purchase.printing.generate_bill import generate_bill_pdf
from item.models.item_model import Item
from item.models.stock_model import Stock
from coa.models import COA
from purchase.models.Tds_model import TDS
from purchase.models.Bill_Item_model import Bill_Item
from salescustomer.models.Tcs_model import TCS
from transaction .models import MasterTransaction,ChargeTransaction
from transaction.serializers import ChargeTransactionSerializer
from utility import render_to_pdf
from purchase.serializers.Bill_Item_serializers import GETBillItemSerializer
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import DjangoModelPermissions, IsAuthenticated
from rest_framework.decorators import api_view, permission_classes,authentication_classes
from purchase.models.Po_model import PO
from django.db import transaction
from registration.models import Feature


#Bill File Download Section
class BillFileDownloadListAPIView(generics.ListAPIView):
    
    def get(self, request, bill_id, format=None):
        queryset = Bill.objects.get(bill_id=bill_id)
        if queryset.attach_file:
            #Get the Attach file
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
        
        
#Generate the pdf bill
class BillGeneratePdf(View):
    def get(self, request, bill_id, *args, **kwargs):
        bill = Bill.objects.get(bill_id=bill_id)
        # Get The Bill By bill id
        # and Then Serialize the data
        serializer = BillSerializer(bill)
        print(serializer.data)
        # get the Company data In Estimate (company_id) related
        print(bill.company_id.company_id)
        company = Company.objects.get(company_id=bill.company_id.company_id)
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

#Biill Download In Pdf
class BillDownloadPdf(View):
    def get(self, request, *args, **kwargs):

        # getting the template
        pdf_path = render_to_pdf('invoice.html')

        filename = "bill_%s.pdf" % ("12341231")
        content = "attachment; filename='%s'" % (filename)

        # rendering the template

        with open(pdf_path, 'r') as f:
            file_data = f.read()

        # sending response
        response = FileResponse(file_data, as_attachment=True,
                                filename='hello.pdf', content_type='application/pdf')
        response['Content-Disposition'] = content
        return response


########################################################################################################################
# Bill and Item join
class BillItemGenericAPIView(generics.GenericAPIView, mixins.ListModelMixin, mixins.RetrieveModelMixin):
    queryset = Bill.objects.all()
    serializer_class = JoinBillAndBillItemSerializer
    authentication_classes=[TokenAuthentication]
    
    def get(self, request, pk=None):
        if pk:
            return_data = self.retrieve(request, pk).data
            return Response({
                'data': return_data
            })
        return self.list(request)


import time

#Get the Bill By Company Id Wise
@api_view(['GET'])
@authentication_classes([TokenAuthentication])

def billshortbycompanyid(request, comp_id,branch_id):
    
    # Get the 'limit' and 'offset' parameters from the query string
    limit = int(request.GET.get('limit', 10))  # Default limit is 10 if not provided
    offset = int(request.GET.get('offset', 0))  # Default offset is 0 if not provided

    # Build the response links for pagination
    url = str(request.build_absolute_uri()).split("?")[0]
    start = time.time()
    objs = Bill.objects.select_related('vendor_id').prefetch_related('bill_items').filter(company_id=comp_id,branch_id=branch_id).order_by('-created_date')
    response = {
        'next': url + f"?limit={limit}&offset={offset + limit}",
        'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
        "count": objs.count()
    }


    items = objs[offset:offset + limit]

    # Serialize the items and return the paginated response
    response['results'] = ForPaginationJoinBillAndBillItemSerializer(items, many=True).data
    end = time.time()
    print(f"time take is {end-start}")
    return Response(response)



#Bill By Vendor id wise
#Hown Many Bill Of one vendor
@api_view(['GET'])
@authentication_classes([TokenAuthentication])

def Billrefbyvendorid(request, pk):
    vendor = Vendor.objects.get(vendor_id=pk)
    bills=Bill.objects.filter(vendor_id=vendor)
    print('Bills Is here',bills)
    response_list=[]
    for bill in bills:
        bill_id=bill.bill_id
        bill_serial=bill.bill_serial
        vendor_id=bill.vendor_id.vendor_id
   
        response_dict = {"vendor_id":vendor_id,"bill_id":bill_id,"bill_serial":bill_serial}
        response_list.append(response_dict)  
    return Response(response_list)




import time

# api for get bill by company id and bill id
@api_view(['GET'])
@authentication_classes([TokenAuthentication])

def download_bill_data(request, comp_id,bill_id):


    bl = Bill.objects.select_related('vendor_id','company_id').prefetch_related('charges').get(company_id=comp_id,bill_id=bill_id)
    serializers = JoinBillAndBillItemSerializer(bl)
    output_pdf=f"Bill_{datetime.datetime.now().timestamp()}.pdf"

    html = generate_bill_pdf(data=serializers.data,output_path=os.path.join("media/purchase/",output_pdf))
    return html
#return Response(response)

def download_bl(request, file_name):
    file_path = f"media/{file_name}"
   # with codecs.open(file_path, 'r',encoding="utf8",errors='ignore') as f:            
    response = FileResponse(open(file_path,'rb'),as_attachment=True)
    #response = FileResponse(file_data, as_attachment=True,                              
    return response
################################################################################




# get bill by vendor id(Response for this api is its return all invoices as per respective  vendor)


@api_view(['GET'])
@authentication_classes([TokenAuthentication])

def billbyvendorid(request, pk):
    vendor = Vendor.objects.get(vendor=pk)
    # cust_queryset=Customer.objects.prefetch_related()
    print('cust_queryset', vendor)
    # customer=cust_queryset.objects.filter(customer_id=pk)

    print('vendor', vendor)
    serializer = billbyvendorSerializer(vendor, many=False)
    return Response(serializer.data)





#Bill Creation Section
class BillitemsViewSet(viewsets.ModelViewSet):
    queryset = Bill_Item.objects.all()
    serializer_class = BillItemSerializer
    authentication_classes=[TokenAuthentication]
    

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        count = Feature.objects.get(user_id=request.user.id).bill_remaining
        print(count, 'Bill')
        if count <= 0:
            return Response({"message": "You dont have access to this service please upgrade plan"}, status=401)
        bill_data_converte = request.data['data']

      
       
        # Bill Convert Str to Dict Code
        bill_data = json.loads(bill_data_converte)
        #bill_data=bill_data_converte
        bill_file_data = request.FILES.get('attach_file')
        print("purchaseorder_data", type(bill_file_data))

     
        TCS_id = bill_data.get("tcs_id")
        if TCS_id is not None:
            TCS_id = TCS.objects.get(tcs_id=TCS_id)

        TDS_id = bill_data.get("tds_id")
        if TDS_id is not None:
            TDS_id = TDS.objects.get(tds_id=TDS_id)

            
        comp_id = bill_data["company_id"]
        if comp_id is not None:
            comp_id = Company.objects.get(company_id=comp_id)  
            
            
            
        ven_id = bill_data["vendor_id"]
        if ven_id is not None:
            ven_id = Vendor.objects.get(vendor_id=ven_id)
      
        Branch_id= bill_data["branch_id"]
        branch_id = Branch.objects.get(branch_id=Branch_id)
        # if Branch_id is not None:
        #     Branch_id=Branch.objects.get(branch_id=Branch_id)

        bill_items = bill_data["bill_items"]
        bill_data['amount_due'] = bill_data["total"]
        bill_serializer = BillSerializer(data=bill_data)
        if bill_serializer.is_valid():
            bill_id=bill_serializer.save()
            bill_id.attach_file = bill_file_data
            bill_id.save()
        else:
            print(bill_serializer.errors)
            return Response(bill_serializer.errors, 400)
        charges_items = bill_data['charges_items']
        if charges_items:
            for each in charges_items:
                each['bill_id'] = bill_id.bill_id
                ser = ChargeTransactionSerializer(data=each)

                if not ser.is_valid():
                    print(ser.errors)
                else:
                    ser.save()
                    print(ser.data['chg_transaction_id'])
                    chg = ChargeTransaction.objects.get(chg_transaction_id=ser.data['chg_transaction_id'])
                    bill_id.charges.add(chg)
                    bill_id.save()
        # Bill Fields
        if bill_id.is_converted == True:
            if bill_id.From_convt_type == "PO to Bill":
                print("*********************", bill_id.is_converted)
                
                # Assign the relevant fields from the estimate object to the invoice object:            
                bill_id.From_convt_id = bill_data['convt_id']
                bill_id.From_convt_ref_no = bill_data['convt_ref_no']
                bill_id.From_convt_serial = bill_data['convt_serial']
                bill_id.From_is_converted = bill_data["is_converted"]
                print("////////////////////////////////////////", bill_id.From_is_converted)
                bill_id.From_convt_type = bill_data['convt_type']
                bill_id.save() 
                
                print("OHHHHHHHHHHHHHHHHH")
                
                # Get estimate by converted id 
                po = PO.objects.get(po_id=bill_data['convt_id'])
                print("estimate Object is Here", bill_data.From_convt_id)
                if not po.To_is_converted:
                    po.To_convt_id = bill_data.From_convt_id
                    po.To_convt_ref_no = bill_data.From_convt_ref_no
                    po.To_convt_serial = bill_data.From_convt_serial
                    po.To_is_converted = bill_data.From_is_converted
                    po.To_convt_type = bill_data.From_convt_type
                    po.save()
                else:
                    return Response("This Estimate Already Converted")
        account_payable = COA.objects.get(company_id=comp_id, account_subhead='Account Payables',isdefault=True)
        for items in bill_data["bill_items"]:
            item_obj = Item.objects.get(item_id=items["item_id"])
            billed_items = Bill_Item.objects.create(bill_id=bill_id,
                                                    item_id=item_obj,
                                                    coa_id=COA.objects.get(
                                                        coa_id=items["coa_id"]),
                                                    #customer_id = SalesCustomer.objects.get(customer_id=bill_items[i]["customer_id"]),
                                                    item_name=items["item_name"],
                                                    rate=items["rate"],
                                                    quantity=int(float(items["quantity"])),
                                                    tax_rate=items["tax_rate"],
                                                    tax_name=items["tax_name"],
                                                    tax_type=items["tax_type"],
                                                    cgst_amount=items["cgst_amount"],
                                                    sgst_amount=items["sgst_amount"],
                                                    igst_amount=items["igst_amount"],
                                                    discount=items["discount"],
                                                    cess_rate=items['cess_rate'],
                                                    cess_amount=items['cess_amount'],
                                                    amount=items["amount"])
            billed_items.save()
            print("bill_items1", billed_items, type(billed_items))
            
            #This Section is Stock Main Section 
            #All The Value Save In Stock Table Section
            #The Sales Stock Value To Be Decrease means Stock Out field be 

            track_inventory= item_obj.track_inventory
            coa=item_obj.inventory_account
            print(">>>>>>>>>>>>>>>>>>>>{coa}>>>>>>>>")
            amount= float(items['amount'])
            # item_discount =
            try:
                current_assets_last_stock=Stock.objects.filter(item_id=item_obj.item_id).latest('created_date')
                current_stock_amount=current_assets_last_stock.amount
                
            except Stock.DoesNotExist:
                current_stock_amount=0
                
                
            print('inventory',coa)
            if track_inventory==True:
                stock_items=Stock.objects.create(
                    item_id=items['item_id'],
                    item_name=items["item_name"],
                    stock_in=items["quantity"],
                    amount=float(current_stock_amount)+amount,
                    rate= items["rate"],
                    quantity=items["quantity"],
                   
                    ref_id=bill_id.bill_id,
                    ref_tblname='Bill',
                    module='Purchase',
                    formname='Bill',
                    stage='Add Stages',
                    date=bill_data["bill_date"],
                    branch_id=branch_id,
                    company_id=comp_id)
                TO_COA = COA.objects.get(coa_id=coa)
                print('item rate',stock_items.rate)
                print('item quantity',stock_items.quantity)
                stkmast = MasterTransaction.objects.create(
                    L1detail_id=bill_id.bill_id,
                    L1detailstbl_name='Bill',
                    L2detail_id=stock_items.st_id,
                    L2detailstbl_name='Stock',
                    main_module='Purchase',
                    module='Bill',
                    sub_module='Bill',
                    transc_deatils='Bill',
                    banking_module_type='Bill',
                    journal_module_type='Bill',
                    trans_date=bill_data["bill_date"],
                    trans_status='Manually Added',
                    debit=amount,
                    to_account=TO_COA.coa_id,
                    to_acc_type=TO_COA.account_type,
                    to_acc_head=TO_COA.account_head,
                    to_acc_subhead=TO_COA.account_subhead,
                    to_acc_name=TO_COA.account_name,
                    credit=amount,
                    from_account=account_payable.coa_id,
                    from_acc_type=account_payable.account_type,
                    from_acc_head=account_payable.account_head,
                    from_acc_subhead=account_payable.account_subhead,
                    from_acc_name=account_payable.account_name,
                    company_id=comp_id,
                    branch_id=branch_id,
                    vendor_id=ven_id)
                stkmast.save()

            else:
                coa = item_obj.purchase_account
                TO_COA = COA.objects.get(coa_id=coa)
                #FROM_COA = COA.objects.get(company_id=comp_id,coa_id=purchase_account)
                billmast = MasterTransaction.objects.create(
                    L1detail_id=bill_id.bill_id,
                    L1detailstbl_name='Bill',
                    # L2detail_id=L2detail_id,
                    # L2detailstbl_name=L2detailstbl_name,
                    main_module='Purchase',
                    module='Bill',
                    sub_module='Bill',
                    transc_deatils='Bill',
                    banking_module_type='Bill',
                    journal_module_type='Bill',
                    trans_date=bill_data["bill_date"],
                    trans_status='Manually Added',
                    debit=amount,
                    to_account=TO_COA.coa_id,
                    to_acc_type=TO_COA.account_type,
                    to_acc_head=TO_COA.account_head,
                    to_acc_subhead=TO_COA.account_subhead,
                    to_acc_name=TO_COA.account_name,
                    credit=amount,
                    from_account=account_payable.coa_id,
                    from_acc_type=account_payable.account_type,
                    from_acc_head=account_payable.account_head,
                    from_acc_subhead=account_payable.account_subhead,
                    from_acc_name=account_payable.account_name,
                    vendor_id=ven_id,
                    branch_id=branch_id,
                    company_id=comp_id)
                billmast.save() 
                
        try:    
            # 0%GST and 0%IGST Calculation
            #0 % Taxtion Is the UserSelection User Can Select the 0% Tax This 0 is Added the Tax Section
            Zero_tax=bill_data.get('bill_items')
            GST_TAX=None
            if GST_TAX==Zero_tax[0] is not None:
                GST_TAX=Zero_tax[0].get('selected_tax_name',{}).get('tax_name')
            else:
                pass
        except AttributeError:
            pass

        IGST_TAX = GST_TAX
        if GST_TAX=='GST0 [0%]':
            Both_Tax=GST_TAX   
        else:
            Both_Tax=None
           
        if IGST_TAX=='IGST0 [0%]':
            IGST_0=IGST_TAX
        else:
            IGST_0=None
            print('no')
        # User Can the Send the data in request the this data added in this empty list and 
        #this list can perform the operation 
        # all the values are not equal to zero the added the list
        #list added item to add the master transaction table
        #chnges of this transaction debit credit and to from account
        
       
        bill_data['tds_amount']=abs(float(bill_data['tds_amount']))
        transaction_list = [] #This Empty List added the append 
        if float(bill_data['cgst_total'])>0  or Both_Tax:
            transaction_list.append(["Input CGST", "cgst_total"],)
        if float(bill_data['sgst_total'])>0 or Both_Tax:
            transaction_list.append(["Input SGST", "sgst_total"])
        if float(bill_data['igst_total']) >0 or IGST_0:
            transaction_list.append(["Input IGST", "igst_total"],)            
        if float(bill_data['tcs_amount'])>0:
            transaction_list.append(["TCS Receivable", "tcs_amount"],)
        if float(bill_data['cess_total']) > 0:
            transaction_list.append(["Input CESS", "cess_total"], )
        if float(bill_data['total_charges']) > 0:
            transaction_list.append(["Input Charges", "total_charges"], )
        for transaction in transaction_list:
            print(transaction)
            #List Of index added 0 is get Account_name
            TO_COA = COA.objects.get(company_id=comp_id,account_name=transaction[0])
            print('""""""""""""', TO_COA)
            billmast = MasterTransaction.objects.create(
                L1detail_id=bill_id.bill_id,
                L1detailstbl_name='Bill',
                main_module='Purchase',
                module='Bill',
                sub_module='Bill',
                transc_deatils='Bill',
                banking_module_type='Bill',
                journal_module_type='Bill',
                trans_date=bill_data["bill_date"],
                trans_status='Manually Added',
                debit=bill_data[transaction[1]],
                to_account=TO_COA.coa_id,
                to_acc_type=TO_COA.account_type,
                to_acc_head=TO_COA.account_head,
                to_acc_subhead=TO_COA.account_subhead,
                to_acc_name=TO_COA.account_name,
                credit=bill_data[transaction[1]],
                from_account=account_payable.coa_id,
                from_acc_type=account_payable.account_type,
                from_acc_head=account_payable.account_head,
                from_acc_subhead=account_payable.account_subhead,
                from_acc_name=account_payable.account_name,
                vendor_id=ven_id,
                branch_id=branch_id,
                company_id=comp_id)
            billmast.save()

        # This TDS Section
        transaction_list_tds=[]
        #Tds View Section tds diff tcs is to Account and From Account is Diffrance
        if float(bill_data['tds_amount'])>0:
            transaction_list_tds.append(["TDS Payable", "tds_amount"],)
        for transaction in transaction_list_tds:
            print(transaction)
            #List Of index added 0 is get Account_name
            TO_COA = COA.objects.get(company_id=comp_id,account_name=transaction[0])
            print('""""""""""""', TO_COA)
            billmast = MasterTransaction.objects.create(
                L1detail_id=bill_id.bill_id,
                L1detailstbl_name='Bill',
                main_module='Purchase',
                module='Bill',
                sub_module='Bill',
                transc_deatils='Bill',
                banking_module_type='Bill',
                journal_module_type='Bill',
                trans_date=bill_data["bill_date"],
                trans_status='Manually Added',
                debit=bill_data[transaction[1]],
                to_account=account_payable.coa_id,
                to_acc_type=account_payable.account_type,
                to_acc_head=account_payable.account_head,
                to_acc_subhead=account_payable.account_subhead,
                to_acc_name=account_payable.account_name,
                credit=bill_data[transaction[1]],
                from_account=TO_COA.coa_id,
                from_acc_type=TO_COA.account_type,
                from_acc_head=TO_COA.account_head,
                from_acc_subhead=TO_COA.account_subhead,
                from_acc_name=TO_COA.account_name,
                vendor_id=ven_id,
                branch_id=branch_id,
                company_id=comp_id)
            billmast.save()


            
        # Group By Bill item
        #Multiple item Send the request Group the coa_id 
        # Bill item Transaction Changes is the Sum of all Item
        #All The Transaction Sum is Store Credit and Debit Side

        # coa_amount_dict = {}
        # for bill_item in bill_items:
        #
        #     print("NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN")
        #     print(type(bill_item))
        #     if coa_amount_dict.get(bill_item['coa_id']) is None:
        #         coa_amount_dict[bill_item['coa_id']
        #                         ] = bill_item['amount']
        #     else:
        #         coa_amount_dict[bill_item['coa_id']] = float(coa_amount_dict[bill_item['coa_id']]) + float(bill_item['amount'])

        # Loop through each unique coa_id

                        
        #user selected discount this code will be executed
        #get the COA Table discount Account 
        if float(bill_data['discount'])>0:
            discount_account=bill_data['discount_account']
            TO_COA = account_payable
            disc_acc =COA.objects.get(company_id=comp_id, coa_id=discount_account)
            print('Discount Account is',discount_account,type(discount_account))
            

            print('""""""""""""', TO_COA)
            billmast = MasterTransaction.objects.create(
                L1detail_id=bill_id.bill_id,
                L1detailstbl_name='Bill',
                main_module='Purchase',
                module='Bill',
                sub_module='Bill',
                transc_deatils='Bill',
                banking_module_type='Bill',
                journal_module_type='Bill',
                trans_date=bill_data["bill_date"],
                trans_status='Manually Added',
                debit=bill_data['discount'],
                to_account=TO_COA.coa_id,
                to_acc_type=TO_COA.account_type,
                to_acc_head=TO_COA.account_head,
                to_acc_subhead=TO_COA.account_subhead,
                to_acc_name=TO_COA.account_name,
                credit=bill_data['discount'],
                from_account=disc_acc.coa_id,
                from_acc_type=disc_acc.account_type,
                from_acc_head=disc_acc.account_head,
                from_acc_subhead=disc_acc.account_subhead,
                from_acc_name=disc_acc.account_name,
                vendor_id=ven_id,
                branch_id=branch_id,
                company_id=comp_id)
            billmast.save()
        serializer = BillSerializer(bill_id)  # browser
        return Response(serializer.data)

from rest_framework.views import APIView
class BillUpdateView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def put(self,request,pk):

        bill_file_data = None
        try:
            bill_data=request.data['data']
            bill_data = json.loads(bill_data)
            bill_file_data = request.FILES.get('attach_file')
        except:
            bill_data = request.data
        bill = Bill.objects.get(bill_id=pk)
        comp_id = bill_data["company_id"]
        branch_id = Branch.objects.get(branch_id=bill_data["branch_id"])
        if comp_id is not None:
            comp_id = Company.objects.get(company_id=comp_id)
        ven_id = bill_data["vendor_id"]
        if ven_id is not None:
            ven_id = Vendor.objects.get(vendor_id=ven_id)
        # delete related data
        bill.bill_items.all().delete()
        ChargeTransaction.objects.filter(bill_id=bill).delete()

        Stock.objects.filter(ref_id=bill.bill_id).delete()

        MasterTransaction.objects.filter(L1detail_id=bill.bill_id).delete()
        bill_items = bill_data["bill_items"]
        bill_data['amount_due'] = bill_data["total"]
        bill_serializer = BillSerializer(bill,data=bill_data)
        if bill_serializer.is_valid():
            bill_id = bill_serializer.save()
            if bill_file_data:
                bill_id.attach_file = bill_file_data
            bill_id.save()
        else:
            print(bill_serializer.errors)
            return Response(bill_serializer.errors, 400)
        charges_items = bill_data['charges_items']
        print(charges_items)
        # charges_items =
        if charges_items:

            for each in charges_items:
                each['bill_id'] = bill_id.bill_id
                data = {'chg_id':each['chg_id'],'bill_id':bill.bill_id,'total_amt':each['total_amt'],
                        'amt':each['amt'],'name':each['name']}
                ser = ChargeTransactionSerializer(data=data)
                if not ser.is_valid():
                    print(ser.errors)
                else:
                    ser.save()
                    print(ser.data)
                    chg = ChargeTransaction.objects.get(chg_transaction_id=ser.data['chg_transaction_id'])
                    print(chg)
                    bill_id.charges.add(chg)
                    bill_id.save()
        account_payable = COA.objects.get(company_id=comp_id, account_subhead='Account Payables',isdefault=True)
        for items in bill_items:
            item_obj = Item.objects.get(item_id=items["item_id"])
            billed_items = Bill_Item.objects.create(bill_id=bill_id,
                                                    item_id=item_obj,
                                                    coa_id=COA.objects.get(
                                                        coa_id=items["coa_id"]),

                                                    item_name=items["item_name"],
                                                    rate=items["rate"],
                                                    quantity=items["quantity"],
                                                    tax_rate=items["tax_rate"],
                                                    tax_name=items["tax_name"],
                                                    tax_type=items["tax_type"],
                                                    cgst_amount=items["cgst_amount"],
                                                    sgst_amount=items["sgst_amount"],
                                                    igst_amount=items["igst_amount"],
                                                    discount=items["discount"],
                                                    cess_rate=items['cess_rate'],
                                                    cess_amount=items['cess_amount'],
                                                    amount=items["amount"])
            billed_items.save()
            track_inventory = item_obj.track_inventory

            amount = float(items['amount'])
            try:
                current_assets_last_stock = Stock.objects.filter(item_id=item_obj.item_id).latest('created_date')
                current_stock_amount = current_assets_last_stock.amount

            except Stock.DoesNotExist:
                current_stock_amount = 0
            print(int(float(items["quantity"])))
            if track_inventory == True:
                stock_items = Stock.objects.create(
                    item_id=items['item_id'],
                    item_name=items["item_name"],
                    stock_in=int(float(items["quantity"])),
                    amount=float(current_stock_amount) + amount,
                    rate=items["rate"],
                    quantity=int(float(items["quantity"])),

                    ref_id=bill_id.bill_id,
                    ref_tblname='Bill',
                    module='Purchase',
                    formname='Bill',
                    stage='Add Stages',
                    date=bill_data["bill_date"],
                    branch_id=branch_id,
                    company_id=comp_id)
                TO_COA = COA.objects.get(coa_id=item_obj.inventory_account)
                MasterTransaction.objects.create(
                    L1detail_id=bill_id.bill_id,
                    L1detailstbl_name='Bill',
                    L2detail_id=stock_items.st_id,
                    L2detailstbl_name='Stock',
                    main_module='Purchase',
                    module='Bill',
                    sub_module='Bill',
                    transc_deatils='Bill',
                    banking_module_type='Bill',
                    journal_module_type='Bill',
                    trans_date=bill_data["bill_date"],
                    trans_status='Manually Added',
                    debit=amount,
                    to_account=TO_COA.coa_id,
                    to_acc_type=TO_COA.account_type,
                    to_acc_head=TO_COA.account_head,
                    to_acc_subhead=TO_COA.account_subhead,
                    to_acc_name=TO_COA.account_name,
                    credit=amount,
                    from_account=account_payable.coa_id,
                    from_acc_type=account_payable.account_type,
                    from_acc_head=account_payable.account_head,
                    from_acc_subhead=account_payable.account_subhead,
                    from_acc_name=account_payable.account_name,
                    branch_id=branch_id,
                    company_id=comp_id,
                    vendor_id=ven_id)
            else:
                coa = item_obj.purchase_account
                TO_COA = COA.objects.get(coa_id=coa)
                MasterTransaction.objects.create(
                    L1detail_id=bill_id.bill_id,
                    L1detailstbl_name='Bill',
                    # L2detail_id=L2detail_id,
                    # L2detailstbl_name=L2detailstbl_name,
                    main_module='Purchase',
                    module='Bill',
                    sub_module='Bill',
                    transc_deatils='Bill',
                    banking_module_type='Bill',
                    journal_module_type='Bill',
                    trans_date=bill_data["bill_date"],
                    trans_status='Manually Added',
                    debit=amount,
                    to_account=TO_COA.coa_id,
                    to_acc_type=TO_COA.account_type,
                    to_acc_head=TO_COA.account_head,
                    to_acc_subhead=TO_COA.account_subhead,
                    to_acc_name=TO_COA.account_name,
                    credit=amount,
                    from_account=account_payable.coa_id,
                    from_acc_type=account_payable.account_type,
                    from_acc_head=account_payable.account_head,
                    from_acc_subhead=account_payable.account_subhead,
                    from_acc_name=account_payable.account_name,
                    vendor_id=ven_id,
                    branch_id=branch_id,
                    company_id=comp_id)
        Both_Tax = None
        IGST_0 = None
        transaction_list = [] #This Empty List added the append
        if float(bill_data['cgst_total'])>0  or Both_Tax:
            transaction_list.append(["Input CGST", "cgst_total"],)
        if float(bill_data['sgst_total'])>0 or Both_Tax:
            transaction_list.append(["Input SGST", "sgst_total"])
        if float(bill_data['igst_total']) >0 or IGST_0:
            transaction_list.append(["Input IGST", "igst_total"],)
        if float(bill_data['tcs_amount'])>0:
            transaction_list.append(["TCS Receivable", "tcs_amount"],)
        if float(bill_data['cess_total']) > 0:
            transaction_list.append(["Input CESS", "cess_total"], )
        if float(bill_data['total_charges']) > 0:
            transaction_list.append(["Input Charges", "total_charges"], )
        for transaction in transaction_list:
            TO_COA = COA.objects.get(company_id=comp_id, account_name=transaction[0])
            MasterTransaction.objects.create(
                L1detail_id=bill_id.bill_id,
                L1detailstbl_name='Bill',
                main_module='Purchase',
                module='Bill',
                sub_module='Bill',
                transc_deatils='Bill',
                banking_module_type='Bill',
                journal_module_type='Bill',
                trans_date=bill_data["bill_date"],
                trans_status='Manually Added',
                debit=bill_data[transaction[1]],
                to_account=TO_COA.coa_id,
                to_acc_type=TO_COA.account_type,
                to_acc_head=TO_COA.account_head,
                to_acc_subhead=TO_COA.account_subhead,
                to_acc_name=TO_COA.account_name,
                credit=bill_data[transaction[1]],
                from_account=account_payable.coa_id,
                from_acc_type=account_payable.account_type,
                from_acc_head=account_payable.account_head,
                from_acc_subhead=account_payable.account_subhead,
                from_acc_name=account_payable.account_name,
                vendor_id=ven_id,
                branch_id=branch_id,
                company_id=comp_id)
        transaction_list_tds = []
        if float(bill_data['tds_amount'])>0:
            transaction_list_tds.append(["TDS Payable", "tds_amount"],)
        for transaction in transaction_list_tds:
            print(transaction)
            #List Of index added 0 is get Account_name
            TO_COA = COA.objects.get(company_id=comp_id,account_name=transaction[0])
            print('""""""""""""', TO_COA)
            billmast = MasterTransaction.objects.create(
                L1detail_id=bill_id.bill_id,
                L1detailstbl_name='Bill',
                main_module='Purchase',
                module='Bill',
                sub_module='Bill',
                transc_deatils='Bill',
                banking_module_type='Bill',
                journal_module_type='Bill',
                trans_date=bill_data["bill_date"],
                trans_status='Manually Added',
                debit=bill_data[transaction[1]],
                to_account=account_payable.coa_id,
                to_acc_type=account_payable.account_type,
                to_acc_head=account_payable.account_head,
                to_acc_subhead=account_payable.account_subhead,
                to_acc_name=account_payable.account_name,
                credit=bill_data[transaction[1]],
                from_account=TO_COA.coa_id,
                from_acc_type=TO_COA.account_type,
                from_acc_head=TO_COA.account_head,
                from_acc_subhead=TO_COA.account_subhead,
                from_acc_name=TO_COA.account_name,
                vendor_id=ven_id,
                branch_id=branch_id,
                company_id=comp_id)
        if float(bill_data['discount']) > 0:
            discount_account = bill_data['discount_account']
            TO_COA = account_payable
            disc_acc = COA.objects.get(company_id=comp_id, coa_id=discount_account)
            print('Discount Account is', discount_account, type(discount_account))
            print('""""""""""""', TO_COA)
            MasterTransaction.objects.create(
                L1detail_id=bill_id.bill_id,
                L1detailstbl_name='Bill',
                main_module='Purchase',
                module='Bill',
                sub_module='Bill',
                transc_deatils='Bill',
                banking_module_type='Bill',
                journal_module_type='Bill',
                trans_date=bill_data["bill_date"],
                trans_status='Manually Added',
                debit=bill_data['discount'],
                to_account=TO_COA.coa_id,
                to_acc_type=TO_COA.account_type,
                to_acc_head=TO_COA.account_head,
                to_acc_subhead=TO_COA.account_subhead,
                to_acc_name=TO_COA.account_name,
                credit=bill_data['discount'],
                from_account=disc_acc.coa_id,
                from_acc_type=disc_acc.account_type,
                from_acc_head=disc_acc.account_head,
                from_acc_subhead=disc_acc.account_subhead,
                from_acc_name=disc_acc.account_name,
                vendor_id=ven_id,
                branch_id=branch_id,
                company_id=comp_id)
        return Response(bill_serializer.data,status=201)
#Bill updation Section
class BillUpdate3ViewSet(viewsets.ModelViewSet):
    queryset = Bill.objects.all()
    serializer_class = Bill
    authentication_classes=[TokenAuthentication]
    

    @transaction.atomic
    def update(self, request, pk, *args, **kwargs):
        bill_file_data = None
        try:
            bill_data=request.data['data']
            bill_data = json.loads(bill_data)
            bill_file_data = request.FILES.get('attach_file')
        except:
            bill_data = request.data


        bill = Bill.objects.get(bill_id=pk)
        comp_id = Company.objects.get(company_id=bill_data["company_id"])
        ven_id = Vendor.objects.get(
            vendor_id=bill_data["vendor_id"])
        
        #account receivable varibale are declaret the chart of account of to side from item and taxation Section 
        #and Discount time this chartof Account is From Side
       
        # Invoice Item Looping
        for bill_item_data in bill_data['bill_items']:
           # Item are find Out Section
           
            try:
                try:
                    bill_item = Bill_Item.objects.get(item_id=bill_item_data['item_id'],bill_id=bill)
                    
                except KeyError:
                    bill_item=None
                    
                  
                                
            except Bill_Item.DoesNotExist:
                bill_item=None
            
            # Invoice Item Are Find the update this Code Section   
            if bill_item is not None:
                
                item_serializer=GETBillItemSerializer(bill_item,data=bill_item_data)
                if item_serializer.is_valid():
                    item_serializer.save()
                else:
                    return Response(item_serializer.errors, status=400)
                   
            else:
                try:
                    # Get The Chart Of Account and item Id Of the Item Related
                    coa=COA.objects.get(coa_id=bill_item_data["coa_id"])
                    item=Item.objects.get(item_id=bill_item_data["item_id"])
                except KeyError:
                    coa=None
                    item=None
                
                try:
                    #Item Does Not Exist Of Invoice item To Creating The Invoice Item Section
                    bill_items = Bill_Item.objects.create(bill_id=bill,
                                                        item_id=item, 
                                                        coa_id=coa,
                                                        item_name=bill_item_data["item_name"],
                                                        rate=bill_item_data["rate"],
                                                        quantity=bill_item_data["quantity"],
                                                        tax_rate=bill_item_data["tax_rate"],
                                                        tax_name=bill_item_data["tax_name"],
                                                        tax_type=bill_item_data["tax_type"],
                                                        sgst_amount=bill_item_data["sgst_amount"],
                                                        cgst_amount=bill_item_data["cgst_amount"],
                                                        igst_amount=bill_item_data["igst_amount"],
                                                        # taxamount=item["taxamount"],
                                                        amount=bill_item_data["amount"])
                    bill_items.save()
                   
                except KeyError:
                    pass                 
                
                    
                
            
        #this Section Is Invoice Data Update Serializer Through
        bill_data['amount_due'] = bill_data["total"]
        serializer = BillSerializer(bill, data=bill_data)

        if serializer.is_valid():

            bill_id=serializer.save()
            if bill_file_data:
                bill_id.attach_file = bill_file_data
            bill_id.save()
            # return Response({"data":serializer.data})
        else:
             return Response(serializer.errors, status=400)
        
        stock_item_list=[]
        stock_transactiom_item_list=[]
        account_payable = COA.objects.get(company_id=comp_id, account_subhead='Account Payables',isdefault=True)

        for bill_item_stock in bill_data['bill_items']:
            print('For Loop Is Excuted')
            stock_item_list.append(bill_item_stock['item_id'])
            try: 
                
                stock_item=Stock.objects.get(item_id=bill_item_stock['item_id'],ref_id=bill.bill_id)
           
                print('okk')     
                item_value=Item.objects.get(item_id=bill_item_stock["item_id"])
                current_assets_last_stock=Stock.objects.filter(item_id=item_value.item_id).latest('created_date')
            
                print("updating stock", bill_item_stock['quantity'], bill_item_stock['item_id'])
                stock_item.stock_in=float(bill_item_stock['quantity'])
                stock_item.rate=float(current_assets_last_stock.rate)
                stock_item.amount=float(current_assets_last_stock.rate)*float(bill_item_stock['quantity'])
                stock_item.quantity=float(bill_item_stock['quantity'])
                stock_item.save()
                stock_transactiom_item_list.append(stock_item)
                stock_mast=MasterTransaction.objects.get(L2detail_id=stock_item.st_id,L1detail_id=bill_id.bill_id)
                stock_mast.debit=stock_item.rate*stock_item.quantity,
                stock_mast.credit=stock_item.rate*stock_item.quantity,
                print('Updateing Sucessfully')
            except Stock.DoesNotExist:
                    
                items_inventory=bill_data.get('bill_items')
                print('Inventory Tracked item is ',items_inventory)
                track_inventory=bill_item_stock.get('selected_item_name',{}).get('track_inventory')
                print('Inventory Tracked item is ',items_inventory)
                coa=items_inventory[0].get('coa_id')
                amount=items_inventory[0].get('amount')
                item_value=Item.objects.get(item_id=bill_item_stock["item_id"])
                
                try:
                    current_assets_last_stock=Stock.objects.filter(item_id=item_value.item_id).latest('created_date')
                    current_stock_amount=current_assets_last_stock.amount
                   
                except Stock.DoesNotExist:
                    current_stock_amount=0
                    
                    
                
                if track_inventory==True:
                    stk_in=Stock.objects.filter(item_id=bill_item_stock["item_id"]).exclude(stock_in=0).order_by('created_date')
                    stk_out=Stock.objects.filter(item_id=bill_item_stock["item_id"]).exclude(stock_out=0).order_by('created_date')        
                    stock_int_items = stk_in
                    
                    
                    stock_items=Stock.objects.create(
                        item_id=bill_item_stock['item_id'],
                        item_name=bill_item_stock["item_name"],
                        stock_in=bill_item_stock["quantity"],
                        amount=current_stock_amount+(bill_item_stock["quantity"] * bill_item_stock["rate"]),
                        rate= bill_item_stock["rate"],
                        quantity=bill_item_stock["quantity"],
                        #stock_on_hand=current_stock_on_hand+bill_item_stock["quantity"],
                        ref_id=bill_id.bill_id,
                        ref_tblname='Bill',
                        module='Purchase',
                        formname='Bill',
                        stage='Add Stages',
                        date=bill_data["bill_date"],               
                        company_id=comp_id)
                        
                #This Section Is Stock Journal Transaction 
                #Stock Charetd Account name is Inventory Assets
                    # if track_inventory == True:
                    print('New Item Are Created in Stock',stock_items)    
                    TO_COA = COA.objects.get(company_id=comp_id,account_name='Inventory Assets')
                    print('Stock is Created master Transaction Start')
                    stkmast = MasterTransaction.objects.create(
                        L1detail_id=bill_id.bill_id,
                        L1detailstbl_name='Bill',
                        L2detail_id=stock_items.st_id,
                        L2detailstbl_name='Stock',
                        main_module='Purchase',
                        module='Bill',
                        sub_module='Bill',
                        transc_deatils='Bill',
                        banking_module_type='Bill',
                        journal_module_type='Bill',
                        trans_date=bill_data["bill_date"],
                        trans_status='Manually Added',
                        debit=stock_items.rate*stock_items.quantity,
                        to_account=TO_COA.coa_id,
                        to_acc_type=TO_COA.account_type,
                        to_acc_head=TO_COA.account_head,
                        to_acc_subhead=TO_COA.account_subhead,
                        to_acc_name=TO_COA.account_name,
                        credit=stock_items.rate*stock_items.quantity,
                        from_account=account_payable.coa_id,
                        from_acc_type=account_payable.account_type,
                        from_acc_head=account_payable.account_head,
                        from_acc_subhead=account_payable.account_subhead,
                        from_acc_name=account_payable.account_name,
                        company_id=comp_id,
                        vendor_id=ven_id)
                    stkmast.save()
                   
                else:
                    print('Transaction Completed Start')
                    TO_COA = COA.objects.get(coa_id=coa)
                    #FROM_COA = COA.objects.get(company_id=comp_id,coa_id=purchase_account)
                    billmast = MasterTransaction.objects.create(
                        L1detail_id=bill_id.bill_id,
                        L1detailstbl_name='Bill',
                        # L2detail_id=L2detail_id,
                        # L2detailstbl_name=L2detailstbl_name,
                        main_module='Purchase',
                        module='Bill',
                        sub_module='Bill',
                        transc_deatils='Bill',
                        banking_module_type='Bill',
                        journal_module_type='Bill',
                        trans_date=bill_data["bill_date"],
                        trans_status='Manually Added',
                        debit=amount,
                        to_account=account_payable.coa_id,
                        to_acc_type=account_payable.account_type,
                        to_acc_head=account_payable.account_head,
                        to_acc_subhead=account_payable.account_subhead,
                        to_acc_name=account_payable.account_name,
                        credit=amount,
                        from_account=TO_COA.coa_id,
                        from_acc_type=TO_COA.account_type,
                        from_acc_head=TO_COA.account_head,
                        from_acc_subhead=TO_COA.account_subhead,
                        from_acc_name=TO_COA.account_name,
                        vendor_id=ven_id,
                        company_id=comp_id)
                    billmast.save() 

        
        
       
        try:    
            # 0%GST and 0%IGST Calculation
            #0 % Taxtion Is the UserSelection User Can Select the 0% Tax This 0 is Added the Tax Section
            Zero_tax=bill_data.get('bill_items')
            GST_TAX=None
            if GST_TAX==Zero_tax[0] is not None:
                GST_TAX=Zero_tax[0].get('selected_tax_name',{}).get('tax_name')
            else:
                pass
        except AttributeError:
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
        
       
        bill_data['tds_amount']=abs(float(bill_data['tds_amount']))
        transaction_list = [] #This Empty List added the append 
        print("Transaction List is here",)
        if float(bill_data['cgst_total'])>0  or Both_Tax:
            transaction_list.append(["Input CGST", "cgst_total"],)
        if float(bill_data['sgst_total'])>0 or Both_Tax:
            transaction_list.append(["Input SGST", "sgst_total"])
        if float(bill_data['igst_total']) >0 or IGST_0:
            transaction_list.append(["Input IGST", "igst_total"],)            
        if float(bill_data['tcs_amount'])>0:
            transaction_list.append(["TCS Receivable", "tcs_amount"],)
        if float(bill_data['cess_total']) > 0:
            transaction_list.append(["Input CESS", "cess_total"], )
        if float(bill_data['total_charges']) > 0:
            transaction_list.append(["Input Charges", "total_charges"], )
        # if(float(bill_data['tds_amount'])) > 0:
        #     transaction_list.append(["TDS Payable", "tds_amount"] )
        acc_from_list=[]
        acc_to_list=[]
        for transaction in transaction_list:
            for account_transaction in [transaction[0]]:
                acc_to_list.append(account_transaction)
                print('input tax  isisss is herer',account_transaction)
                if account_transaction is not None:
                    try:
                        #this Section is List Addded Charted Of account Updated                
                        account_list=MasterTransaction.objects.get(to_acc_name=account_transaction,L1detail_id=bill_id.bill_id)
                        account_list.updateBalance(bill_data[transaction[1]], bill_data[transaction[1]])
                        account_list.credit=bill_data[transaction[1]]
                        account_list.debit=bill_data[transaction[1]]
                        account_list.save()
                        print('Tax Suessfully updated')
            
                    except MasterTransaction.DoesNotExist:
            
                        print('Tax Transaction Is Created')
            #List Of index added 0 is get Account_name
                        TO_COA = COA.objects.get(company_id=comp_id,account_name=transaction[0])
                        print('""""""""""""', TO_COA)
                        billmast = MasterTransaction.objects.create(
                            L1detail_id=bill_id.bill_id,
                            L1detailstbl_name='Bill',
                            main_module='Purchase',
                            module='Bill',
                            sub_module='Bill',
                            transc_deatils='Bill',
                            banking_module_type='Bill',
                            journal_module_type='Bill',
                            trans_date=bill_data["bill_date"],
                            trans_status='Manually Added',
                            debit=bill_data[transaction[1]],
                            to_account=TO_COA.coa_id,
                            to_acc_type=TO_COA.account_type,
                            to_acc_head=TO_COA.account_head,
                            to_acc_subhead=TO_COA.account_subhead,
                            to_acc_name=TO_COA.account_name,
                            credit=bill_data[transaction[1]],
                            from_account=account_payable.coa_id,
                            from_acc_type=account_payable.account_type,
                            from_acc_head=account_payable.account_head,
                            from_acc_subhead=account_payable.account_subhead,
                            from_acc_name=account_payable.account_name,
                            vendor_id=ven_id,
                            company_id=comp_id)
                        billmast.save()


          
            #  This Sectio Is Discount 
            # Diffrance in Tax Section And Disscount Section Is Tax Side From Account Is Discount Section To Side
            #and Discount From Side Account is Tax Side is To side
            #Change The Credit and Debit side 

        transaction_list_tds = []
        if float(bill_data['tds_amount']) > 0:
            transaction_list_tds.append(["TDS Payable", "tds_amount"])
            for transaction in transaction_list:
                for account_transaction in [transaction[0]]:
                    acc_to_list.append(account_transaction)
                    print('input tax  isisss is herer', account_transaction)
                    if account_transaction is not None:
                        try:
                            # this Section is List Addded Charted Of account Updated
                            account_list = MasterTransaction.objects.get(to_acc_name=account_transaction,
                                                                         L1detail_id=bill_id.bill_id)
                            account_list.updateBalance(bill_data[transaction[1]], bill_data[transaction[1]])
                            account_list.credit = bill_data[transaction[1]]
                            account_list.debit = bill_data[transaction[1]]
                            account_list.save()
                            print('Tax Suessfully updated')

                        except MasterTransaction.DoesNotExist:

                            print('Tax Transaction Is Created')
                            # List Of index added 0 is get Account_name
                            TO_COA = COA.objects.get(company_id=comp_id, account_name=transaction[0])
                            print('""""""""""""', TO_COA)
                            billmast = MasterTransaction.objects.create(
                                L1detail_id=bill_id.bill_id,
                                L1detailstbl_name='Bill',
                                main_module='Purchase',
                                module='Bill',
                                sub_module='Bill',
                                transc_deatils='Bill',
                                banking_module_type='Bill',
                                journal_module_type='Bill',
                                trans_date=bill_data["bill_date"],
                                trans_status='Manually Added',
                                debit=bill_data[transaction[1]],
                                to_account=account_payable.coa_id,
                                to_acc_type=account_payable.account_type,
                                to_acc_head=account_payable.account_head,
                                to_acc_subhead=account_payable.account_subhead,
                                to_acc_name=account_payable.account_name,
                                credit=bill_data[transaction[1]],
                                from_account=TO_COA.coa_id,
                                from_acc_type=TO_COA.account_type,
                                from_acc_head=TO_COA.account_head,
                                from_acc_subhead=TO_COA.account_subhead,
                                from_acc_name=TO_COA.account_name,
                                vendor_id=ven_id,
                                company_id=comp_id)
                            billmast.save()
        try:
            #This Section is Disscount will Be find to this code will Be Excuted
            discount_account=bill_data['discount_account']
            if discount_account is not None:
                discount_acc =COA.objects.get(company_id=comp_id, coa_id=discount_account)
                discount_acc_name=discount_acc.account_name
                print(f"------------------{discount_acc_name}")
                item_discount_list=MasterTransaction.objects.get(to_acc_name=discount_acc_name,L1detail_id=bill_id)
                item_discount_list.updateBalance(bill_data['discount'], bill_data['discount'])
                item_discount_list.credit=bill_data['discount']
                item_discount_list.debit=bill_data['discount']
                item_discount_list.save()
            
        # This Section List are addded the Disscount Create mastertransaction new entry    
        except Exception as e:
            print(e)
            discount_account = bill_data['discount_account']
            print("discount account not found",COA.objects.get(company_id=comp_id, coa_id=discount_account).account_name)
            if float(bill_data['discount'])>0:
                  
                discount_account=bill_data['discount_account']
                TO_COA = COA.objects.get(coa_id=account_payable.coa_id)
                account_payable = COA.objects.get(company_id=comp_id, coa_id=discount_account)
                print('Discount Account is', account_payable, type(discount_account))

                print('""""""""""""', TO_COA)
                billmast = MasterTransaction.objects.create(
                    L1detail_id=bill_id.bill_id,
                    L1detailstbl_name='Bill',
                    main_module='Purchase',
                    module='Bill',
                    sub_module='Bill',
                    transc_deatils='Bill',
                    banking_module_type='Bill',
                    journal_module_type='Bill',
                    trans_date=bill_data["bill_date"],
                    trans_status='Manually Added',
                    debit=bill_data['discount'],
                    to_account=TO_COA.coa_id,
                    to_acc_type=TO_COA.account_type,
                    to_acc_head=TO_COA.account_head,
                    to_acc_subhead=TO_COA.account_subhead,
                    to_acc_name=TO_COA.account_name,
                    credit=bill_data['discount'],
                    from_account=account_payable.coa_id,
                    from_acc_type=account_payable.account_type,
                    from_acc_head=account_payable.account_head,
                    from_acc_subhead=account_payable.account_subhead,
                    from_acc_name=account_payable.account_name,
                    vendor_id=ven_id,
                    company_id=comp_id)
                billmast.save()
        


        
        
        print('Stock item list is ',stock_item_list,'bill id is',bill_id)
        trans_stock_list= Stock.objects.filter(ref_id=bill_id.bill_id).exclude(item_id__in=stock_item_list)
        print('Start The item Is ready to delete',trans_stock_list)
        for trans_stock in trans_stock_list:
            mast_stock=trans_stock.st_id
            transaction_stock= MasterTransaction.objects.filter(L1detail_id=bill_id.bill_id,L2detail_id=str(mast_stock)).delete()
            print('Deleted Stock Transaction item Name is ',transaction_stock)
        
        del_stock= Stock.objects.filter(ref_id=bill_id.bill_id).exclude(item_id__in=stock_item_list).delete()
        print('Ohhh Stock is deleted',del_stock)
        
     
        
      #this Section Is the Delete the Trnsaction Not Fined is List Mens Remove the Transaction
        #master_stock variable is the remaning of stock item in master transaction
        master_stock_list=[]
        master_stock= MasterTransaction.objects.filter(L1detail_id=bill_id.bill_id,L2detailstbl_name='Stock')
        for stock_trans_mast in master_stock:
            master_stock_list.append(stock_trans_mast.to_acc_name)
        print('acc List Is here',acc_to_list)
        print('master_stock_list is herer',master_stock_list)
        to_and_from=acc_from_list+acc_to_list
        Both_List=to_and_from+master_stock_list
       
        topics = MasterTransaction.objects.filter(L1detail_id=bill_id.bill_id).exclude(to_acc_name__in=Both_List).exclude(from_acc_name__in=Both_List).delete()
        print('Both List Is here',Both_List)
        bill_item_list=Bill_Item.objects.filter(bill_id=bill_id.bill_id).exclude(item_id__in=stock_item_list).delete()

        serializer = BillSerializer(bill_id)    
        return Response(serializer.data)
        
        
@api_view(['GET'])
@authentication_classes([TokenAuthentication])

def getbillitembybillid(request, bill_id):
    object = Bill_Item.objects.filter(bill_id=bill_id)
    serializer = GETBillItemSerializer(object, many=True)
    return Response(serializer.data)  


# Get search details by bill serial number
@api_view(['GET'])
@authentication_classes([TokenAuthentication])

def getBillDetailsBybill_serial(request, bill_serial,company_id,branch_id):
    
    limit = int(request.GET['limit'])
    offset = int(request.GET['offset'])
    bills = Bill.objects.filter(company_id=company_id,branch_id=branch_id,bill_serial__icontains=bill_serial)
    url = str(request.build_absolute_uri()).split("?")[0]
    response = {'next': url + f"?limit={limit}&offset={offset + limit}",
                'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
                "count": bills.count()}
    
    instance = bills[offset:offset + limit]
    serializer = ForPaginationJoinBillAndBillItemSerializer(instance, many=True)
    
    response['results'] = serializer.data
    return Response(response)


@api_view(['GET'])
@authentication_classes([TokenAuthentication])

def getBillDetailsByvendor_name(request, company_id,vendor_name,branch_id):
    limit = int(request.GET['limit'])
    offset = int(request.GET['offset'])
    bills = Bill.objects.filter(company_id=company_id,
                                branch_id=branch_id,
                                vendor_id__vendor_name__icontains=vendor_name)
    url = str(request.build_absolute_uri()).split("?")[0]
    response = {'next': url + f"?limit={limit}&offset={offset + limit}",
                'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
                "count": bills.count()}

    instance = bills[offset:offset + limit]
    serializer = ForPaginationJoinBillAndBillItemSerializer(instance, many=True)

    response['results'] = serializer.data
    return Response(response)