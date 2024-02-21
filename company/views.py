from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import viewsets, generics
from .models import Company, Branch
from .serializers import CompanySerializer, AllCompanyNameSerializer,CompanySerializerUpdate, ShortBranchSerializer, BranchSerializer
from rest_framework.decorators import api_view

import config
from coa .models import *
from rest_framework.pagination import PageNumberPagination
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import DjangoModelPermissions, IsAuthenticated,SAFE_METHODS
from rest_framework.decorators import api_view, permission_classes,authentication_classes
from rest_framework import permissions
from django.db import connection
from django.http import JsonResponse
from salescustomer.models.Paymentmode_model import PaymentMode
from item.models.item_model import Item
from item.models.stock_model import Stock
from salescustomer.models.Salescustomer_model import SalesCustomer
from purchase.models.Vendor_model import Vendor
from salescustomer.models.Tcs_model import TCS
from purchase.models.Tds_model import TDS
from salescustomer.models.Employee_model import Employee
from transaction.models import Charges
from registration.models import Subscribe
from salescustomer.models.Paymentterms_model import PaymentTerms
from django.db import connections
import copy
from django.db import transaction
from datetime import date
from report.models import AccountBalance
from transaction.models import MasterTransaction
class StandardResultsSetPagination(PageNumberPagination):
    page_size = 1
    page_size_query_param = 'page_size'
    max_page_size = 1000



class companyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
    pagination_class = StandardResultsSetPagination
    authentication_classes=[TokenAuthentication]
    # permission_classes=[IsAuthenticated]


    @transaction.atomic
    def create(self, request, *args, **kwargs):
        # if Company.objects.filter(user=request.user).count() > 0:
        #     return Response({"message":"Company Already created"},status=400)# company Data Serialize
        is_copied_coa = request.data.get("is_copied_coa", False)  # Use get() to handle missing key gracefully
        company_id = request.data.get("company_id",None)
        is_new_company = request.data.get('is_new_company',True)
        financial_year = request.data.get('financial_year',None)

        if is_new_company == "false":

            if Company.objects.filter(user=request.user,financial_year=financial_year).exists():
                return Response({"message":"Financial Year Company already Exist"},status=400)
        print(is_copied_coa,company_id)
        data = request.data
        if company_id:
            data._mutable=True
            del data['company_id']
            data['logo_image'] = None


        serializer = CompanySerializer(data=data)

        if serializer.is_valid():

            company = serializer.save(user=request.user)
            sub = Subscribe.objects.get(
                user_id=request.user
            )
            sub.company_id.add(company)
            print(company_id)
            if company_id:
                obj = Company.objects.get(company_id=company_id)
                company.logo_image = obj.logo_image
                company.save()

            Base_COAS = BaseCOA.objects.all()
            for basecoa in Base_COAS:
                COA.objects.create(
                    account_head=basecoa.account_head,
                    account_subhead=basecoa.account_subhead,
                    account_name=basecoa.account_name,
                    account_type=basecoa.account_type,
                    isdefault=True,
                    company_id=company
                )
            for each in ["Card", "Cash", "Online"]:
                PaymentMode.objects.create(
                    payment_mode=each,
                    company_id=company
                )
            if company_id:  # No need for comparison with True
                rows = COA.objects.filter(company_id=company_id,isdefault=False)
                items = Item.objects.filter(company_id=company_id)
                customers = SalesCustomer.objects.filter(company_id=company_id)
                vendors = Vendor.objects.filter(company_id=company_id)
                terms = PaymentTerms.objects.filter(company_id=company_id)
                tds = TDS.objects.filter(company_id=company_id)
                tcs = TCS.objects.filter(company_id=company_id)
                charges = Charges.objects.filter(company_id=company_id)
                employees = Employee.objects.filter(company_id=company_id)

                for row in rows:
                    COA.objects.create(
                        account_head=row.account_head,
                        account_subhead=row.account_subhead,
                        account_name=row.account_name,
                        account_type=row.account_type,
                        isdefault=False,
                        company_id=company
                    )
                for item in items:
                    purchase_account = COA.objects.get(coa_id=item.purchase_account)
                    sales_account = COA.objects.get(coa_id=item.sales_account)
                    coa_inventory = None
                    if item.track_inventory:
                        inventory = COA.objects.get(coa_id=item.inventory_account)
                        coa_inventory,_ = COA.objects.get_or_create(
                            company_id=company,
                            account_type=inventory.account_type,
                            account_head=inventory.account_head,
                            account_subhead=inventory.account_subhead,
                            account_name=inventory.account_name,
                        )
                    id = copy.deepcopy(item.item_id)
                    coa_purchase,_ = COA.objects.get_or_create(
                        company_id=company,
                        account_type=purchase_account.account_type,
                        account_head=purchase_account.account_head,
                        account_subhead=purchase_account.account_subhead,
                        account_name=purchase_account.account_name,
                    )
                    coa_sales,_ = COA.objects.get_or_create(
                        company_id=company,
                        account_type=sales_account.account_type,
                        account_head=sales_account.account_head,
                        account_subhead=sales_account.account_subhead,
                        account_name=sales_account.account_name,
                    )
                    item.purchase_account = coa_purchase.coa_id
                    item.sales_account = coa_sales.coa_id
                    item.inventory_account = coa_inventory.coa_id if coa_inventory else None
                    item.item_id = None
                    item.company_id = company
                    item.save()
                    if item.track_inventory:
                        stocks = Stock.objects.filter(item_id=id)
                        for stock in stocks:
                            stock.st_id = None
                            stock.company_id = company
                            stock.item_id = item.item_id
                            stock.save()

                for customer in customers:
                    customer.customer_id = None
                    customer.company_id = company
                    customer.save()
                for vendor in vendors:
                    vendor.vendor_id = None
                    vendor.company_id = company
                    vendor.save()
                for term in terms:
                    term.payment_id = None
                    term.company_id = company
                    term.save()
                for td in tds:
                    td.tds_id = None
                    td.company_id = company
                    td.save()
                for tc in tcs:
                    tc.tcs_id = None
                    tc.company_id = company
                    tc.save()
                for charge in charges:
                    charge.chg_id = None
                    charge.company_id = company
                    charge.save()
                for employee in employees:
                    employee.emp_id = None
                    employee.company_id = company
                    employee.save()
                try:

                    with connections['ocr'].cursor() as cursor:

                        new_company_id = company.company_id
                        cursor.execute(
                            f"INSERT INTO classifier_headersparams (name,user_id,company_id,form_params,params,img_ext_id) (SELECT t.name,t.user_id,'{new_company_id}',t.form_params,t.params,t.img_ext_id FROM classifier_headersparams t WHERE  t. company_id='{company_id}')")
                        print("Inserted")
                except Exception as e:
                    print(e)

                coas_balance = AccountBalance.objects.filter(company_id=company_id)
                for each in coas_balance:
                    coa_id = each.coa_id
                    account_n = each.account_name
                    account_h = each.account_head
                    account_s = each.account_subhead
                    account_t = each.account_type
                    account_balance = each.balance
                    debit,credit = 0,0
                    if account_t in ["Assets", "Expenses"] and account_balance >= 0:
                        debit = account_balance
                    if account_t in ["Assets", "Expenses"] and account_balance < 0:
                        credit = abs(account_balance)
                    if account_t not in ["Assets", "Expenses"] and account_balance >= 0:
                        credit = account_balance
                    if account_t not in ["Assets", "Expenses"] and account_balance < 0:
                        debit = abs(account_balance)
                    try:
                        if debit > 0 or credit > 0:
                            obj = COA.objects.get(
                                account_name=account_n,
                                account_head=account_h,
                                account_subhead=account_s,
                                account_type=account_t,
                                company_id=company)
                            obj.OpenBalance = account_balance
                            obj.save()

                            ob = OpeningBalance.objects.create(
                                coa_id=obj,
                                credit=credit,
                                debit=debit,
                                company_id=company,
                                migration_date=company.books_start_date,
                                notes='new company transfer'
                            )
                            mt = MasterTransaction.objects.create(
                                L1detail_id=ob.ob_id,

                                L1detailstbl_name='OpeningBalance',
                                main_module='COA',
                                module='Chart of Account',
                                sub_module='OpeningBalance',
                                transc_deatils='Opening Balance',
                                banking_module_type='Opening Balance',
                                journal_module_type='Opening Balance',

                                trans_date=company.books_start_date,
                                trans_status="Manually Added",
                                company_id=company)
                            if debit > 0:

                                mt.debit = debit
                                mt.to_account = obj.coa_id
                                mt.to_acc_type = obj.account_type
                                mt.to_acc_head = obj.account_head
                                mt.to_acc_subhead = obj.account_subhead
                                mt.to_acc_name = obj.account_name
                            elif credit > 0:

                                mt.credit = credit
                                mt.from_account = obj.coa_id
                                mt.from_acc_type = obj.account_type
                                mt.from_acc_head = obj.account_head
                                mt.from_acc_subhead = obj.account_subhead
                                mt.from_acc_name = obj.account_name
                            mt.save()
                    except Exception as e:
                        print(e)


            return Response(serializer.data)
        else:
            return Response(serializer.errors, status=400)
  
#region 
# Default Coa Raw query
   
#     def Default_coa(self, company_id):
#         conn = psycopg2.connect(
#         database=config.database_name,
#         user=config.user, 
#         password=config.password,
#         host=config.host,
#         port=config.port
#     )
    
#         # conn.autocommit = True
#         cursor = conn.cursor()

#         sql = f'''CREATE EXTENSION IF NOT EXISTS "uuid-ossp";



# INSERT INTO coa (coa_id, account_type, account_head, account_subhead, account_name, company_id_id)
# VALUES
#         (uuid_generate_v4(), 'Liabilities', 'Current Liabilities', 'Other Current Liabilities', 'Output CGST', '{company_id}'),
#         (uuid_generate_v4(), 'Liabilities', 'Current Liabilities', 'Other Current Liabilities', 'Output IGST', '{company_id}'),
#         (uuid_generate_v4(), 'Liabilities', 'Current Liabilities', 'Other Current Liabilities', 'TCS Payable', '{company_id}'),
#         (uuid_generate_v4(), 'Liabilities', 'Current Liabilities', 'Other Current Liabilities', 'TDS Payable', '{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Current Assets', 'Other Current Assets', 'TCS Receivable', '{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Current Assets', 'Other Current Assets', 'TDS Receivable', '{company_id}'),

#         (uuid_generate_v4(), 'Assets', 'Current Assets', 'Other Current Assets', 'Input IGST', '{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Current Assets', 'Other Current Assets', 'Input CGST', '{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Current Assets', 'Other Current Assets', 'Input SGST', '{company_id}')



# INSERT INTO coa (coa_id, account_type, account_head, account_subhead, company_id_id)
# VALUES

#         (uuid_generate_v4(),'Liabilities', 'Current Liabilities', 'Short Term Borrowings', '{company_id}'),
#         (uuid_generate_v4(),'Liabilities', 'Current Liabilities', 'Other Current Liabilities',   '{company_id}'),
#         (uuid_generate_v4(), 'Liabilities', 'Current Liabilities', 'Short Term Provisions',  '{company_id}'),
#         (uuid_generate_v4(), 'Liabilities', 'Current Liabilities', 'Overseas Tax Payable', '{company_id}'),
#         (uuid_generate_v4(), 'Liabilities', 'Current Liabilities', 'Other Liability', '{company_id}'),
#         (uuid_generate_v4(), 'Liabilities', 'Current Liabilities', 'Credit Card' ,'{company_id}'),
#         (uuid_generate_v4(), 'Liabilities', 'Non Current Liabilities', 'Long Term Liability',  '{company_id}'),
#         (uuid_generate_v4(), 'Liabilities', 'Non Current Liabilities', 'Other Long Term Liability', '{company_id}'),
#         (uuid_generate_v4(), 'LLabilities', 'Non Current Liabilities', 'Long Term Provisions', '{company_id}'),
#         (uuid_generate_v4(), 'Liabilities', 'Non Current Liabilities', 'Long Term Borrowings - Secured', '{company_id}'),
#         (uuid_generate_v4(), 'Liabilities', 'Non Current Liabilities', 'Long Term Borrowings - Unsecured',  '{company_id}'),
#         (uuid_generate_v4(), 'Equity', 'Equity', 'Equity',  '{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Current Assets', 'Cash',  '{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Current Assets', 'Bank', '{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Current Assets', 'Account Receivables', '{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Current Assets', 'Short Term Loans & Advances', '{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Current Assets', 'Stock', '{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Current Assets', 'Current Investments', '{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Current Assets', 'Other Assets','{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Non Current Assets', 'Fixed Assets - Tangible', '{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Non Current Assets', 'Fixed Assets - Intangible', '{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Non Current Assets', 'Intangible Assets under development', '{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Non Current Assets', 'Non current Investments','{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Non Current Assets', 'Deferred Tax Assets','{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Non Current Assets', 'Long term Loans & Advances', '{company_id}'),
#         (uuid_generate_v4(), 'Assets', 'Non Current Assets', 'Other Non current Assets','{company_id}'),
#         (uuid_generate_v4(), 'Income', 'Revenue from Operations', 'Sale of Products','{company_id}'),
#         (uuid_generate_v4(), 'Income', 'Revenue from Operations', 'Sale of Services','{company_id}'),
#         (uuid_generate_v4(), 'Income', 'Revenue from Operations', 'Other Operating Revenues','{company_id}'),
#         (uuid_generate_v4(), 'Income', 'Revenue from Operations', 'Other Financial Services', '{company_id}'),
#         (uuid_generate_v4(), 'Income', 'Other Income', 'Other Income','{company_id}'),
#         (uuid_generate_v4(), 'Expenses', 'Cost of material consumed', 'Cost of material consumed', '{company_id}'),
#         (uuid_generate_v4(), 'Expenses', 'Cost of material consumed', 'Cost of Goods Solds','{company_id}'),
#         (uuid_generate_v4(), 'Expenses', 'Purchases of Stock in Trade', 'Purchases of Stock in Trade',  '{company_id}'),
#         (uuid_generate_v4(), 'Expenses', 'Changes in Inventories', 'Changes in Inventories', '{company_id}'),
#         (uuid_generate_v4(), 'Expenses', 'Employee Benefit expenses', 'Contribution to Provident Funds', '{company_id}'),
#         (uuid_generate_v4(), 'Expenses', 'Employee Benefit expenses', 'Salaries & wages','{company_id}'),
#         (uuid_generate_v4(), 'Expenses', 'Employee Benefit expenses', 'Staff welfare Expenses','{company_id}'),
#         (uuid_generate_v4(), 'Expenses', 'Finance Cost', 'Interest Expenses','{company_id}'),
#         (uuid_generate_v4(), 'Expenses', 'Finance Cost', 'Other Borrowing cost','{company_id}'),
#         (uuid_generate_v4(), 'Expenses', 'Finance Cost', 'Gain/Loss on foreign exchange transactions', '{company_id}'),
#         (uuid_generate_v4(), 'Expenses', 'Other Expenses', 'Other Expenses','{company_id}'),
#         (uuid_generate_v4(), 'Liabilities', 'Current Liabilities', 'Account Payables', '{company_id}')
        


#      '''

#         cursor.execute(sql)
#         conn.commit()
#         conn.close()
#endregion Commenting by Sk comapny creation default COA

#this Section Code is Class return all the company data
class companyList(generics.ListAPIView):
  # Add order_by here
    serializer_class = CompanySerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Company.objects.filter(user=self.request.user).order_by('-created_date')
    
    
#Get the Specific Company Relted Data Return to Company Id Wise
@api_view(['GET'])
#@authentication_classes([TokenAuthentication])
#@permission_classes(( IsAuthenticated,))
def companyDetail(request, pk):
    company = Company.objects.get(company_id=pk)
    serializer = CompanySerializer(company, many=False)
    return Response(serializer.data)

#getallcompanyname


@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes(( IsAuthenticated,))
def AllCompanyNameDetails(request):
    # Get the company queryset and order it by the 'created_date' field in descending order
    company = Company.objects.filter(user=request.user).order_by('-created_date')

    serializer = CompanySerializer(company, many=True)
    return Response(serializer.data)

#geting the company_id and this company id will be updated

@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def companyUpdate(request, pk):
    company = Company.objects.get(company_id=pk)
    serializer = CompanySerializer(instance=company, data=request.data)

    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data)
#Baranch Code Section and this section currently not working 
#client say to active to use this code
#region
#Branch
class branchViewSet(viewsets.ModelViewSet):
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
class branchList(generics.ListAPIView):
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    @api_view(['GET'])
    def branchCreation(request):
        branch = Branch.objects.all()   
        serializer = BranchSerializer(branch, many=True)
        return Response(serializer.data)

#getshortDetails
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def ShortBranchDetails(request):
    branch = Branch.objects.all()   
    serializer = ShortBranchSerializer(branch, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def branchDetail(request, pk):
    branch = Branch.objects.get(branch_id=pk)
    serializer = BranchSerializer(branch, many=False)
    return Response(serializer.data)

@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def branchUpdate(request, pk):
    branch = Branch.objects.get(branch_id=pk)
    serializer = BranchSerializer(instance=branch, data=request.data)

    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data)


#endregion
import json
################ UPDATE COMPANY API ##############################
class CompanyUpdateViewset(viewsets.ModelViewSet):
    queryset=Company.objects.all()
    serializer_class=CompanySerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]

    @transaction.atomic
    def update(self, request, pk, *args, **kwargs):
        company_data = request.data
        file_data = request.FILES.get('logo_image')

        company= Company.objects.get(company_id=pk)
        print(file_data)
        cust_serializers = CompanySerializerUpdate(company, data=company_data)

        if cust_serializers.is_valid():

            cust_serializers.save()
            if file_data:
                company.logo_image = file_data
                company.save()
            msg="Details Updated Successfully"
            return Response(cust_serializers.data)
        else:
            print(cust_serializers.errors)
            return Response(cust_serializers.errors, status=400)

#endregion


import subprocess

def create_database_backup(username, database_name, backup_file):
    try:
        subprocess.run(['pg_dump', '-U', username, '-Fc', database_name, '>', backup_file], shell=True, check=True)
        print("Backup created successfully!")
    except subprocess.CalledProcessError as e:
        print(f"Error creating backup: {e}")




import subprocess

def create_database_backup(username, database_name, backup_file):
    try:
        subprocess.run(['pg_dump', '-U', username, '-Fc', database_name, '>', backup_file], shell=True, check=True)
        print("Backup created successfully!")
    except subprocess.CalledProcessError as e:
        print(f"Error creating backup: {e}")

# Example usage
#create_database_backup('[username]', '[database_name]', '[backup_file].dump')


def group_by_company(data,company_id):
    grouped_data = {}
    print("API IS HEATING")
    data = Company.objects.filter(company_id=company_id).values('company_name', 'financial_year','company_id','alias_name',
                                                                'address','pincode','city','state','company_type','pan_number',
                                                               'gstin','cin' )
    print("API IS HEATING**")
    for entry in data:
        company_name = entry['company_name']
        financial_year = entry['financial_year']
        company_id=entry['company_id']
        alias_name=entry['alias_name']
        address = entry['address']
        pincode = entry['pincode']
        city=entry['city']
        state=entry['state']
        company_type = entry['company_type']
        pan_number = entry['pan_number']
        gstin=entry['gstin']
        cin=entry['cin']
        print("API IS HEATING****")
        if company_name not in grouped_data:
            grouped_data[company_name] = []
            print("**************************API IS HEATING")
        grouped_data[company_name].append(financial_year)
        grouped_data[company_name].append(company_id)
        grouped_data[company_name].append(alias_name)
        grouped_data[company_name].append(address)
        grouped_data[company_name].append(pincode)
        grouped_data[company_name].append(city)
        grouped_data[company_name].append(state)
        grouped_data[company_name].append(company_type)
        grouped_data[company_name].append(pan_number)
        grouped_data[company_name].append(gstin)
        grouped_data[company_name].append(cin)
    print("///////////////////////////",grouped_data)
    return JsonResponse(grouped_data)




@api_view(['GET'])
#@authentication_classes([TokenAuthentication])
#@permission_classes(( IsAuthenticated,))
def GetAllCompanyDetails(request):
    company = Company.objects.all()   
    serializer = CompanySerializer(company, many=True)
    return Response(serializer.data)



# Get search details by customer name 
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def getCompanyDetailsByCompanyrName(request, company_name):
    
    limit = int(request.GET['limit'])
    offset = int(request.GET['offset'])
    
    url = str(request.build_absolute_uri()).split("?")[0]
    response = {'next': url + f"?limit={limit}&offset={offset + limit}",
                'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
                "count":  Company.objects.filter(user=request.user).count()}
    
    instance = Company.objects.filter(company_name__icontains=company_name,user=request.user)[offset:offset + limit]
    serializer = CompanySerializer(instance, many=True)
    
    response['results'] = CompanySerializer(instance, many=True).data
    return Response(response)



@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def getCompanyDetailsByCompanyType(request, company_type):
    
    limit = int(request.GET['limit'])
    offset = int(request.GET['offset'])
    
    url = str(request.build_absolute_uri()).split("?")[0]
    response = {'next': url + f"?limit={limit}&offset={offset + limit}",
                'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
                "count":  Company.objects.filter(user=request.user).count()}
    
    instance = Company.objects.filter(company_type__icontains=company_type,user=request.user)[offset:offset + limit]
    serializer = CompanySerializer(instance, many=True)
    
    response['results'] = CompanySerializer(instance, many=True).data
    return Response(response)