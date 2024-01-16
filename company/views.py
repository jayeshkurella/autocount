from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import viewsets, generics
from .models import Company, Branch
from .serializers import CompanySerializer, AllCompanyNameSerializer, ShortBranchSerializer, BranchSerializer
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

#region
# Api waise Permision  of class use
#region
# class DjangoObjectPermissions(DjangoModelPermissions):
#     def has_object_permission(self, request, view, obj):
#         # authentication checks have already executed via has_permission
#         queryset = self._queryset(view)
#         model_cls = queryset.model
#         user = request.user

#         perms = self.get_required_object_permissions(request.method, model_cls)

#         if not user.has_perms(perms, obj):
#             # If the user does not have permissions we need to determine if
#             # they have read permissions to see 403, or not, and simply see
#             # a 404 response.

#             if request.method in SAFE_METHODS:
#                 print("@@@@@@@@",request)
#                 # Read permissions already checked and failed, no need
#                 # to make another lookup.
#                 raise 

#             read_perms = self.get_required_object_permissions('GET', model_cls)
#             if not user.has_perms(read_perms, obj):
#                 raise 

#             # Has read permissions.
#             return False

#         return True

#endregion





#Pagination Setup page 
#Set the page size


class StandardResultsSetPagination(PageNumberPagination):
    page_size = 1
    page_size_query_param = 'page_size'
    max_page_size = 1000


# This  section Is company Creation 
#company Creation time to table Values Are inserted Company and Coa 
#Featching the BaseCOA to BasCoa Tables and Company will be created to add the Companyid
#in COA Table Menas Multiple Company Created and Sapreate COA
# class companyViewSet(viewsets.ModelViewSet):
#     queryset = Company.objects.all()
#     serializer_class = CompanySerializer
#     pagination_class = StandardResultsSetPagination
#     #authentication_classes=[TokenAuthentication]
#    # permission_classes=[IsAuthenticated]
    
#     def create(self, request, *args, **kwargs):
        
#         # company Data Serialize
#         is_copied_coa = request.data["is_copied_coa"]
#         serialzier = CompanySerializer(data=request.data)
#         if serialzier.is_valid():
#             company = serialzier.save()
#             #self.Default_coa(company.company_id)
#             # Featch the base Coa Data and Store COA table
#             Base_COAS=BaseCOA.objects.all()
#             for basecoa in Base_COAS:
#                 COA.objects.create(
#                     account_head=basecoa.account_head,
#                     account_subhead=basecoa.account_subhead,
#                     account_name=basecoa.account_name,
#                     account_type=basecoa.account_type,
#                     isdefault=True,
#                     company_id_id=str(company.company_id)
#                 )
#             #return Response(serialzier.data)
#             if is_copied_coa==True: 
#                 print("///////////////////////////////",is_copied_coa)
#                 with connection.cursor() as cursor:
#                     cursor.execute('''SELECT *
#                                     FROM coa
#                                     WHERE isdefault = false;''')
                    
#                     rows = cursor.fetchall()
#                     for row in rows:
#                         print(row)
#             return Response(serialzier.data)
#         else:
#             return Response(serialzier.errors, status=400)

from registration.models import Subscribe
class companyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
    pagination_class = StandardResultsSetPagination
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    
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
            print(is_copied_coa)
            if is_copied_coa == "true":  # No need for comparison with True
                rows = COA.objects.filter(company_id=company_id,isdefault=False)
                print(rows)
                for row in rows:

                    COA.objects.create(
                        account_head=row.account_head,
                        account_subhead=row.account_subhead,
                        account_name=row.account_name,
                        account_type=row.account_type,
                        isdefault=False,
                        company_id=company
                    )

            for each in ["Card", "Cash", "Online"]:
                PaymentMode.objects.create(
                    payment_mode=each,
                    company_id=company
                )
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

    serializer = AllCompanyNameSerializer(company, many=True)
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

################ UPDATE COMPANY API ##############################
class CompanyUpdateViewset(viewsets.ModelViewSet):
    queryset=Company.objects.all()
    serializer_class=CompanySerializer
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]

    def partial_update(self, request, pk, *args, **kwargs):
        company_data=request.data


        try:
            company= Company.objects.get(company_id=pk)
            print("////////////////",company)
        except Company.DoesNotExist:
            pass

        cust_serializers = CompanySerializer(company, data=company_data)

        if cust_serializers.is_valid():
                cust_serializers.save()
                msg="Details Updated Successfully" 
                return Response(cust_serializers.data)          
        else:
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