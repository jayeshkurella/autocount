# from logging import exception
# from urllib import response
# from django.db.models.fields import BLANK_CHOICE_DASH
# from django.http.response import Http404, HttpResponse, HttpResponseNotAllowed
# from django.shortcuts import render
# #from autocount.autocount.settings import DATABASES
# from purchase .models import *
# from banking .models import *
# from banking.serializers import *
# from salescustomer.serializers import *
# from rest_framework import viewsets,generics, mixins
# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# import os
# from wsgiref.util import FileWrapper
# from pathlib import Path
# import json
# #from coa .models import COA
# import uuid
# import pandas as pd
# from report .serializers import *

# from transaction.models import MasterTransaction

# #Get All Bank
# class getallbanks(generics.ListAPIView):
#     queryset = Banking.objects.all()
#     serializer_class =  BankingSerializer


# # Banking View Set

# class BankingViewsets(viewsets.ModelViewSet):
#     queryset = Banking.objects.all()
#     serializer_class = BankingSerializer
    
#     def create(self, request, *args, **kwargs):
#         bank_data = request.data
#         #Branch ID request Are Null
#         branch_id=bank_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)
#         #Creating Banking
#         comp_id=Company.objects.get(company_id=bank_data["company_id"])
#         account_type=bank_data["account_type"]
#         global coa_id #Global Declaration Variable For using Outside if elif
        
#         ## Creat the COA ID first so that we can add theCOA id in to the bank table
#         if(account_type =="Bank"):
#             bankcoa =COA.objects.create(
#             #coa_id=bank_id,
#             account_name=bank_data["account_name"],
#             account_code=bank_data["account_code"],
#             account_head="Current Assets",
#             account_subhead="Bank",
#             company_id=comp_id,
#             account_type="Assets")
#             bankcoa.save() 
#             coa_id= bankcoa.coa_id
            
#             # Select The Credit Card Option to Call this Section
#         elif(account_type =="Credit Card"):
#             bankcoa =COA.objects.create(
            
#             account_name=bank_data["account_name"],
#             account_code=bank_data["account_code"],
#             account_type="Liabilites",
#             account_head="Current Liabilites",
#             account_subhead="Credit Card",
#             company_id=comp_id)
            
#             bankcoa.save() 
#             #chatrted Account Addded
#             coa_id= bankcoa.coa_id
            
        
#         bank_id=Banking.objects.create(
#         account_code=bank_data["account_code"],
#         account_name=bank_data["account_name"],
#         account_number=bank_data["account_number"],
#         account_type=bank_data["account_type"],
#         bank_name=bank_data["bank_name"],
#         #status=bank_data["status"],
#         branch_id=branch_id,
#         company_id=comp_id,
#         description=bank_data["description"],
#         ifsc_code=bank_data["ifsc_code"],        
#         coa_id=COA.objects.get(coa_id=coa_id))
        
#         bank_id.save()  
#        #Bank Created
        
#         serializer = BankingSerializer(bank_id)
#         return Response(serializer.data)
  


# # get bankshortbycompanyid
# @api_view(['GET'])
# def getbankshortbycompanyid(request, comp_id):
#     try:
#         company=Company.objects.get(company_id=comp_id)
#         bank = Banking.objects.filter(company_id=company)
#         serializer = BankCompanySerializer(bank,many=True)
#         return Response(serializer.data)
#     except Company.DoesNotExist:
#         return Response("Company Does Not Exist")
#     except Exception as e:
#         return Response(str(e),status=404) 



# ###################################################

# # Transfer to Another Account Add View Set
# class TransferToAnotherAccountViewsets(viewsets.ModelViewSet):
#     queryset = TTAA.objects.all()
#     serializer_class =TransferToAnotherAccountSerializer
#     logger=[]

#         # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction
#     def ValidateDefaults(obj):
#         TransferToAnotherAccountViewsets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
        
        
        
#         retValue=True
#         if branch_id is None:
#             TransferToAnotherAccountViewsets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             TransferToAnotherAccountViewsets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             TransferToAnotherAccountViewsets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False      
#         return retValue

#     def create(self, request, *args, **kwargs):
#        # ttaa_data = request.data
#         ttaa_data_converte= request.data['data']
#         ttaa_data = json.loads(ttaa_data_converte)
#         print("Converted Format is",type(ttaa_data))

#         ttaa_file_data=request.FILES.get('attach_file')
    
#         # GET coa_id in Banking and Pass the bank_id Transaction Table
#         bank=ttaa_data["coa_id"]
#         From_Bank=Banking.objects.get(coa_id=bank)


#         if(TransferToAnotherAccountViewsets.ValidateDefaults(ttaa_data)==False):
#             print(" Ooops!!! Error Occured ",TransferToAnotherAccountViewsets.logger)
#            # exit()
        
#         #  Null value  for Branch and Company

#         branch_id=ttaa_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=ttaa_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)
        
        
#         company_year_id=ttaa_data.get("company_year_id")
#         if company_year_id is not None:
#             company_year_id=Company_Year.objects.get(company_year_id=company_year_id)

#         # Creating the Transfer To another accounting
#         ttaaed_id=TTAA.objects.create(
#         status=ttaa_data["status"],
#         #What if this ID is null , 
#         to_account=ttaa_data['to_account'],
#         amount=ttaa_data['amount'],
#         transfer_to_date=ttaa_data["transfer_to_date"],
#         transfer_to_ref_no=ttaa_data["transfer_to_ref_no"],
#         description=ttaa_data["description"],
#         branch_id=branch_id,
#         attach_file=ttaa_file_data,
#         bank_id=From_Bank,
#         company_id=company_id)
#         ttaaed_id.save()
#         if ttaa_file_data is not None:

#             file_ext = os.path.splitext(ttaa_file_data.name)[1]
#             new_file_path = f'media/TTAA_{ttaaed_id.ttaa_id}{file_ext}' 
#             with open(new_file_path, 'wb+') as destination:
#                 for chunk in ttaa_file_data.chunks():
#                     destination.write(chunk)
#             pth = os.path.join(Path(__file__).parent.parent, new_file_path)
#             print('file is here',pth)
#             ttaaed_id.attach_file=pth
#             ttaaed_id.save()

#         print("Transfer_to_Another_Account",ttaaed_id,type(ttaaed_id))
#        #2 Financial Transaction Prerequisites 
#         ## Credit Transaction 
#         ## SHould be added the amount TO_COA_ID 
#         # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA

#         #bank=ttaa_data["coa_id"]
#         #From_Bank=Banking.objects.get(coa_id=bank)# GET coa_id in Banking and Pass the bank_id Transaction Table
        

#         From_COA=COA.objects.get(coa_id=ttaa_data["coa_id"] )
#         print("coa",From_COA,type(From_COA))
#         print(type(ttaaed_id))

# #Commenting  By Shubham
# #region This a transaction without Master Transaction
# # This Region is the Credit And Debit Transaction the vlaues are Two times
#         TTAAcredittrans=TTAATransaction.objects.create(ttaa_id=ttaaed_id,# Get Coa
#         coa_id= From_COA,
#         bank_id=From_Bank,
#         company_id=company_id,
#         branch_id=branch_id,
#         credit=ttaa_data["amount"],
#         date=ttaa_data["transfer_to_date"],
#         status=ttaa_data["status"],
#         transaction_module=ttaa_data["transaction_module"],
#         transaction_type=ttaa_data["transaction_type"]) 
#         TTAAcredittrans.save() 
#         print("TTAA_data2",TTAAcredittrans,type(TTAAcredittrans))

#         ## Debit Transaction 
#         ## SHould be added the amountto FROM COA_ID 
#         TO_COA = COA.objects.get(coa_id=ttaa_data["to_account"])    # Get coa
#         TTAAdebittrans = TTAATransaction.objects.create(ttaa_id=ttaaed_id,
#         coa_id= TO_COA,
#         branch_id=branch_id,
#         company_id=company_id,
#         bank_id=From_Bank,
#         debit=ttaa_data["amount"],
#         transaction_module=ttaa_data["transaction_module"],
#         transaction_type=ttaa_data["transaction_type"], 
#         date=ttaa_data["transfer_to_date"],
#         status=ttaa_data["status"])
#         TTAAdebittrans.save()  
#         print("TTAA_data3",TTAAdebittrans,type(TTAAdebittrans))
# #endregion

# #region MasterTransaction By Transfer to Another Account

#         TO_COA = COA.objects.get(coa_id=ttaa_data["to_account"])
#         print('""""""""""""',TO_COA)  
#         TTAAmast=MasterTransaction.objects.create(
#         L1detail_id=ttaaed_id.ttaa_id,
#         L1detailstbl_name='TTAA',
#         L2detail_id=From_Bank.bank_id,
#         L2detailstbl_name='BANK',
#         main_module='Banking',
#         module='MonenyOut',
#         sub_module='TTAA',
#         transc_deatils='Transfer to Another Account',
#         banking_module_type=ttaa_data["transaction_module"],
#         journal_module_type=ttaa_data["transaction_module"],
#         trans_date=ttaa_data["transfer_to_date"],
#         trans_status=ttaa_data["status"],
#         debit=ttaa_data["amount"],
#         to_account=TO_COA.coa_id,
#         to_acc_type=TO_COA.account_type,
#         to_acc_head=TO_COA.account_head,
#         to_acc_subhead=TO_COA.account_subhead,
#         to_acc_name=TO_COA.account_name,
#         credit=ttaa_data['amount'],
#         from_account=From_Bank.coa_id.coa_id,        
#         from_acc_type=From_Bank.coa_id.account_type,
#         from_acc_head=From_Bank.coa_id.account_head,
#         from_acc_subhead=From_Bank.coa_id.account_subhead,
#         from_acc_name=From_Bank.coa_id.account_name,
#         company_id=company_id,
#         branch_id=branch_id)
#         TTAAmast.save() 
# #endregion Master Transaction

#         serializer = TransferToAnotherAccountSerializer(ttaaed_id)
#         return Response(serializer.data)




# # Get Short By COA id
# @api_view(['GET'])
# def gettransfertobankbycoaid(request, pk):
#     try:
#         instance = COA.objects.get(pk=pk)
#         serializer =ChartedAccountTTAASerializer(instance)
#         return Response(serializer.data)
#     except COA.DoesNotExist:
#         return Response("COA Does Not Exist")
#     except Exception as e:
#         return Response(str(e),status=404)
# #######################################################################################
# #Card_Payment


# class CardPaymentViewsets(viewsets.ModelViewSet):
#     queryset = CardPayment.objects.all()
#     serializer_class =CardPaymentSerializer
#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction
#     def ValidateDefaults(obj):
#         CardPaymentViewsets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
        
#         company_year_id=obj.get("company_year_id")
#         if company_year_id is not None:
#             company_year_id=Company_Year.objects.get(company_year_id=company_year_id)
        
#         retValue=True
#         if branch_id is None:
#             CardPaymentViewsets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             CardPaymentViewsets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             CardPaymentViewsets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False      
#         return retValue

#     def create(self, request, *args, **kwargs):
#        # card_payment_data = request.data

#         cardpayment_data_converte= request.data['data']
#         print(cardpayment_data_converte)
#         print("CardPaymentData Format is ",type(cardpayment_data_converte))
#         card_payment_data = json.loads(cardpayment_data_converte)
#         print("Converted Format is",type(card_payment_data))

#         card_payment_file_data=request.FILES.get('attach_file')
#         print("cardpayment_data",type(card_payment_file_data))


#         # GET coa_id in Banking and Pass the bank_id Transaction Table
#         bank=card_payment_data["coa_id"]
#         From_Bank=Banking.objects.get(coa_id=bank)



#         if(CardPaymentViewsets.ValidateDefaults(card_payment_data)==False):
#             print(" Ooops!!! Error Occured ",CardPaymentViewsets.logger)
        
#         print(card_payment_data)

#         # Branch and Company Null Value

#         branch_id=card_payment_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=card_payment_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)

#         company_year_id=card_payment_data.get("company_year_id")
#         if company_year_id is not None:
#             company_year_id=Company_Year.objects.get(company_year_id=company_year_id)
#         #Creating CardPayment
#         cardpayments_id=CardPayment.objects.create(
#         status=card_payment_data["status"],        
#         paid_to=card_payment_data['paid_to'],
#         amount=card_payment_data['amount'],
#         card_payment_date=card_payment_data["card_payment_date"],
#         card_payment_ref_no=card_payment_data["card_payment_ref_no"],
#         description=card_payment_data["description"],
#         attach_file=card_payment_file_data,
#         company_id=company_id,
#         bank_id=From_Bank,
#         branch_id=branch_id)
#         cardpayments_id.save()
#         if card_payment_file_data is not None:
#             file_ext = os.path.splitext(card_payment_file_data.name)[1]
#             new_file_path = f'media/CardPayment_{cardpayments_id.cardpayment_id}{file_ext}' 
#             with open(new_file_path, 'wb+') as destination:
#                 for chunk in card_payment_file_data.chunks():
#                     destination.write(chunk)
#             pth = os.path.join(Path(__file__).parent.parent, new_file_path)
#             print('file is here',pth)
#             cardpayments_id.attach_file=pth
#             cardpayments_id.save()
 
#         print("Card_Payment",cardpayments_id,type(cardpayments_id))

#        #2 Financial Transaction Prerequisites 
#         ## Credit Transaction 
#         ## SHould be added the amount TO_COA_ID 
#         # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA
        
#         From_COA= COA.objects.get(coa_id=card_payment_data["coa_id"] )



# #Commenting  By Shubham
# #region This a transaction without Master Transaction
# # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Database
#         card_payment_credittrans=CardPaymentTransaction.objects.create(
#         cardpayment_id=cardpayments_id,
#         coa_id= From_COA,
#         bank_id=From_Bank,
#         company_id=company_id,
#         branch_id=branch_id,
#         credit=card_payment_data["amount"],
#         status=card_payment_data["status"],
#         date=card_payment_data["card_payment_date"],
#         transaction_module=card_payment_data["transaction_module"],
#         transaction_type=card_payment_data["transaction_type"]) 
#         card_payment_credittrans.save() 
#         print("card_payment_data2",card_payment_credittrans,type(card_payment_credittrans))

#      ## Debit Transaction 
#         ## SHould be added the amountto FROM COA_ID 
#         To_COA = COA.objects.get(coa_id=card_payment_data["paid_to"])     
#         card_payment_debittrans = CardPaymentTransaction.objects.create(
#         cardpayment_id=cardpayments_id,
#         coa_id= To_COA,
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         debit=card_payment_data["amount"],
#         transaction_type=card_payment_data["transaction_type"],
#         transaction_module=card_payment_data["transaction_module"],
#         status=card_payment_data["status"],
#         date=card_payment_data["card_payment_date"])
#         card_payment_debittrans.save()  
#         print("card_payment_data3",card_payment_debittrans,type(card_payment_debittrans))

# #endregion

# #region MasterTransaction By Card Payment

         
#         TO_COA = COA.objects.get(coa_id=card_payment_data["paid_to"])
#         print('""""""""""""',TO_COA)  
#         cp_mast=MasterTransaction.objects.create(
#         L1detail_id=cardpayments_id.cardpayment_id,
#         L1detailstbl_name='CardPayment',
#         L2detail_id=From_Bank.bank_id,
#         L2detailstbl_name='BANK',
#         main_module='Banking',
#         module='MonenyOut',
#         sub_module='CardPayment',
#         transc_deatils='Card Payment',
#         banking_module_type=card_payment_data["transaction_module"],
#         journal_module_type=card_payment_data["transaction_module"],
#         trans_date=card_payment_data["card_payment_date"],
#         trans_status=card_payment_data["status"],
#         debit=card_payment_data["amount"],
#         to_account=TO_COA.coa_id,
#         to_acc_type=TO_COA.account_type,
#         to_acc_head=TO_COA.account_head,
#         to_acc_subhead=TO_COA.account_subhead,
#         to_acc_name=TO_COA.account_name,
#         credit=card_payment_data['amount'],
#         from_account=From_Bank.coa_id.coa_id,        
#         from_acc_type=From_Bank.coa_id.account_type,
#         from_acc_head=From_Bank.coa_id.account_head,
#         from_acc_subhead=From_Bank.coa_id.account_subhead,
#         from_acc_name=From_Bank.coa_id.account_name,
#         company_id=company_id,
#         branch_id=branch_id)
#         cp_mast.save() 
       
# #endregion
#         serializer = CardPaymentSerializer(cardpayments_id)
#         return Response(serializer.data)


# # Get Short By COA id
# @api_view(['GET'])
# def getcardpaymentbankbycoaid(request, pk):
#     try:
#         instance = COA.objects.get(pk=pk)
#         serializer=ChartedAccountCardPaymentSerializer(instance)
#         return Response(serializer.data) 
#     except COA.DoesNotExist:
#         return Response("COA Does Not Exist")
#     except Exception as e:
#         return Response(str(e),status=Http404)


# #####################################################################
# #DTOA
# class DTOAViewsets(viewsets.ModelViewSet):
#     queryset =DTOA.objects.all()
#     serializer_class =DTOASerializer
#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction

#     def ValidateDefaults(obj):
#         DTOAViewsets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
#         retValue=True
#         if branch_id is None:
#             DTOAViewsets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             DTOAViewsets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             DTOAViewsets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False      
#         return retValue

#     def create(self, request, *args, **kwargs):
#         dtoa_data_converte= request.data['data']

#         print("#################################################")
#         print(dtoa_data_converte)
#         print("dtoa Format is ",type(dtoa_data_converte))
#         print("#################################################")
       
#         dtoa_data = json.loads(dtoa_data_converte)
#         print("Converted Format is",type(dtoa_data))

#         dtoa_file_data=request.FILES.get('attach_file')
#         print("Dtoa_data",type(dtoa_file_data))

        
#         # GET coa_id in Banking and Pass the bank_id Transaction Table
#         bank=dtoa_data["coa_id"]
#         From_Bank=Banking.objects.get(coa_id=bank)

#         if(DTOAViewsets.ValidateDefaults(dtoa_data)==False):
#             print(" Ooops!!! Error Occured ",DTOAViewsets.logger)
        
#         print(dtoa_data)

#         #Branch and Company Null Value

#         branch_id=dtoa_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=dtoa_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)

#         customer_id=dtoa_data["customer_id"]
#         if customer_id is not None:
#             customer_id=SalesCustomer.objects.get(customer_id=customer_id)
            
            
#         company_year_id=dtoa_data.get("company_year_id")
#         if company_year_id is not None:
#             company_year_id=Company_Year.objects.get(company_year_id=company_year_id)
        

#         # Creating DTOA
#         dtoa_id=DTOA.objects.create(
#         status=dtoa_data["status"],
#         deposit_to_date=dtoa_data["deposit_to_date"],
#         deposit_to_ref_no=dtoa_data["deposit_to_ref_no"],
#         description=dtoa_data["description"],
#         to_account=dtoa_data["to_account"],
#         paid_via=dtoa_data["paid_via"],
#         amount=dtoa_data["amount"],
#         company_id=company_id,
#         branch_id=branch_id,
#         attach_file=dtoa_file_data,
#         bank_id=From_Bank,
#         customer_id=customer_id)    
#         dtoa_id.save()
#         if dtoa_file_data is not None:
#             file_ext = os.path.splitext(dtoa_file_data.name)[1]
#             new_file_path = f'media/DTOA_{dtoa_id.dtoa_id}{file_ext}' 
#             with open(new_file_path, 'wb+') as destination:
#                 for chunk in dtoa_file_data.chunks():
#                     destination.write(chunk)
#             pth = os.path.join(Path(__file__).parent.parent, new_file_path)
#             print('file is here',pth)
#             dtoa_id.attach_file=pth
#             dtoa_id.save()   
#             print(dtoa_id)

#         #2 Financial Transaction Prerequisites 
#         ## Credit Transaction 
#         ## SHould be added the amount TO_COA_ID 
#         # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA

#         From_COA= COA.objects.get(coa_id=dtoa_data["coa_id"] )# GET coa_id in COA

# #Commenting  By Shubham
# #region This a transaction without Master Transaction
# # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Database
#         dtoacredittrans=DTOATransaction.objects.create(
#         dtoa_id=dtoa_id,
#         coa_id= From_COA,
#         bank_id=From_Bank,
#         company_id=company_id,
#         branch_id=branch_id,
#         credit=dtoa_data["amount"],
#         status=dtoa_data["status"],
#         date=dtoa_data["deposit_to_date"],
#         transaction_module=dtoa_data["transaction_module"],
#         transaction_type=dtoa_data["transaction_type"]) 
#         dtoacredittrans.save()

#          ## Debit Transaction 
#         ## SHould be added the amountto FROM COA_ID 
    
#         To_COA = COA.objects.get(coa_id=dtoa_data["to_account"])     
#         dtoadebittrans = DTOATransaction.objects.create(
#         dtoa_id=dtoa_id,
#         coa_id= To_COA,
#         bank_id=From_Bank,
#         company_id=company_id,
#         branch_id=branch_id,
#         attach_file=dtoa_file_data,
#         debit=dtoa_data["amount"],
#         status=dtoa_data["status"],
#         transaction_module=dtoa_data["transaction_module"],
#         date=dtoa_data["deposit_to_date"],
#         transaction_type=dtoa_data["transaction_type"])
#         dtoadebittrans.save()
#         print("dtoa_data3",dtoadebittrans,type(dtoadebittrans))
# #endregion

# #region Of the MasterTransaction of DTOA

#         TO_COA = COA.objects.get(coa_id=dtoa_data["to_account"])
#         dtoamast=MasterTransaction.objects.create(
#         L1detail_id=dtoa_id.dtoa_id,
#         L1detailstbl_name='DTOA',
#         L2detail_id=From_Bank.bank_id,
#         L2detailstbl_name='BANK',
#         main_module='Banking',
#         module='MonenyOut',
#         sub_module='DTOA',
#         transc_deatils='Deposit to Other Account',
#         banking_module_type=dtoa_data["transaction_module"],
#         journal_module_type=dtoa_data["transaction_module"],
#         trans_date=dtoa_data["deposit_to_date"],
#         trans_status=dtoa_data["status"],
#         debit=dtoa_data["amount"],
#         to_account=TO_COA.coa_id,
#         to_acc_type=TO_COA.account_type,
#         to_acc_head=TO_COA.account_head,
#         to_acc_subhead=TO_COA.account_subhead,
#         to_acc_name=TO_COA.account_name,
#         credit=dtoa_data['amount'],
#         from_account=From_Bank.coa_id.coa_id,        
#         from_acc_type=From_Bank.coa_id.account_type,
#         from_acc_head=From_Bank.coa_id.account_head,
#         from_acc_subhead=From_Bank.coa_id.account_subhead,
#         from_acc_name=From_Bank.coa_id.account_name,
#         company_id=company_id,
#         branch_id=branch_id)
#         dtoamast.save()
# #endregion
#         serializer = DTOASerializer(dtoa_id)
#         return Response( serializer.data)


# # GET DeposittoBank By Coaid
# @api_view(['GET'])
# def getdeposittobankbycoaid(request, pk):
#     try:
#         instance = COA.objects.get(pk=pk)
#         serializer =ChartedAccountDTOASerializer(instance)
#         return Response(serializer.data)
#     except COA.DoesNotExist:
#         return("COA Does Not Exist")
#     except Exception as e:
#         return Response(str(e),status=Http404)





# class DtoaItemGenericAPIView(generics.GenericAPIView, mixins.ListModelMixin, mixins.RetrieveModelMixin):
#     queryset = COA.objects.all()
#     serializer_class = ChartedAccountDTOASerializer
    
#     def get(self, request, pk=None):
#         if pk:
#             return_data = self.retrieve(request, pk).data
#             return_data['attach_file'] ='dtoafile_download/{}/'.format(pk)
#             return Response({
#                 'data' : return_data
#             })
#         return self.list(request) 
    

# ##################################################################
# #Payment Refund
# class PaymentRefundViewsets(viewsets.ModelViewSet):
#     queryset =RefundMaster.objects.all()
#     serializer_class =Refund_Serializer
#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction

#     def ValidateDefaults(obj):
#         PaymentRefundViewsets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
       
#         retValue=True
#         if branch_id is None:
#             PaymentRefundViewsets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             PaymentRefundViewsets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             PaymentRefundViewsets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False
             
#         return retValue

#     def create(self, request, *args, **kwargs):
#         paymentrefund_data= request.data

#         # GET coa_id in Banking and Pass the bank_id Transaction Table and Main Details Table
#         bank=paymentrefund_data["coa_id"]
#         From_Bank=Banking.objects.get(coa_id=bank)


#         if(PaymentRefundViewsets.ValidateDefaults(paymentrefund_data)==False):
#             print(" Ooops!!! Error Occured ",PaymentRefundViewsets.logger)
        
#         print(paymentrefund_data)

#        # Branch and Company Null value

#         branch_id=paymentrefund_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=paymentrefund_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)

#         customer_id=paymentrefund_data["customer_id"]
#         if customer_id is not None:
#             customer_id=SalesCustomer.objects.get(customer_id=customer_id)
            
#         company_year_id=paymentrefund_data.get("company_year_id")
#         if company_year_id is not None:
#             company_year_id=Company_Year.objects.get(company_year_id=company_year_id)

#         Customeradvanced_id=paymentrefund_data["ca_id"]
#         print("Customer Advanced id is ",Customeradvanced_id,type(Customeradvanced_id))

#         is_bank_transaction="True"
#         if is_bank_transaction == "True":
            
            
#             #Creat Payment Refund
#             paymentrefund_id=RefundMaster.objects.create(
#             company_id=company_id,
#             customer_id=customer_id,
#             branch_id=branch_id,
#             bank_id=From_Bank,
#             is_bank_transaction=True,
#             refrence_id=Customeradvanced_id,
#             coa_id=COA.objects.get(coa_id=paymentrefund_data["coa_id"]),
#             refund_date=paymentrefund_data["payment_refund_date"],
#             is_cust_advance_refund_generated=paymentrefund_data["is_payment_refund_generated"],
#             refund_ref_no=paymentrefund_data["payment_refund_ref_no"],
#             payment_mode=paymentrefund_data["paid_via"],
#         # form_type=paymentrefund_data["form_type"],
#             status=paymentrefund_data  ["status"],
#             serial_ref=paymentrefund_data["payment_serial"],
#             description=paymentrefund_data["description"],
#             balance_amount_ref=paymentrefund_data["amount_excess"],
#             amount_ref=paymentrefund_data["amount_received"])
#             paymentrefund_id.save()
#             print(paymentrefund_id)

#         #2 Financial Transaction Prerequisites 
#             ## Credit Transaction 
#             ## SHould be added the amount TO_COA_ID 
#             # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA


#     #Commenting  By Shubham
#     #region This a transaction without Master Transaction
#     # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Database

#             From_COA= COA.objects.get(coa_id=paymentrefund_data["coa_id"] )
#             paymnetrefundcredittrans=PaymentRefundsTransaction.objects.create(
#             rm_id=paymentrefund_id,
#             coa_id= From_COA,
#             bank_id=From_Bank,
#             company_id=company_id,
#             branch_id=branch_id,
#             customer_id=customer_id,
#             credit=paymentrefund_data["amount"],
#             date=paymentrefund_data["payment_refund_date"],
#             status=paymentrefund_data["status"],
#             transaction_module=paymentrefund_data["transaction_module"],
#             transaction_type=paymentrefund_data["transaction_type"]) 
#             paymnetrefundcredittrans.save()
#             print("paymnetrefund_data2",paymnetrefundcredittrans,type(paymnetrefundcredittrans))
        
#             #PaymentRefund Debit trasction
#             #as this is the  credit entry hence the type is amount_received
#             TO_COA= COA.objects.get(company_id=company_id,account_name="Account Receivables")        
#             paymnetrefunddebittrans=PaymentRefundsTransaction.objects.create(
#             rm_id=paymentrefund_id,
#             coa_id= TO_COA,
#             company_id=company_id,
#             branch_id=branch_id,
#             bank_id=From_Bank,
#             customer_id=customer_id,
#             debit=paymentrefund_data["amount"],
#             status=paymentrefund_data["status"],
#             date=paymentrefund_data["payment_refund_date"],
#             transaction_module=paymentrefund_data["transaction_module"],
#             transaction_type=paymentrefund_data["transaction_type"]) 
#             paymnetrefunddebittrans.save()
#             print("paymnetrefund_data3",paymnetrefunddebittrans,type(paymnetrefunddebittrans))

#     #endregion


#     #region This Section is MasterTransaction 


#             custadv=CustomerAdvance.objects.get(ca_id=paymentrefund_data['ca_id'])
#             TO_COA= COA.objects.get(company_id=company_id,account_name="Account Receivables")
#             print('""""""""""""',TO_COA)  
#             paymnetmast=MasterTransaction.objects.create(
#             L1detail_id=paymentrefund_id.rm_id,
#             L1detailstbl_name='Refund Master',
#             L2detail_id=From_Bank.bank_id,
#             L2detailstbl_name='BANK',
#             L3detail_id=custadv.ca_id,
#             L3detailstbl_name='Customer Advanced',
#             main_module='Banking',
#             module='MonenyOut',
#             sub_module='Customer Advanced Refund',
#             transc_deatils='Customer Advanced refund',
#             banking_module_type=paymentrefund_data["transaction_module"],
#             journal_module_type=paymentrefund_data["transaction_module"],
#             trans_date=paymentrefund_data["payment_refund_date"],
#             trans_status=paymentrefund_data["status"],
#             debit=paymentrefund_data["amount"],
#             to_account=TO_COA.coa_id,
#             to_acc_type=TO_COA.account_type,
#             to_acc_head=TO_COA.account_head,
#             to_acc_subhead=TO_COA.account_subhead,
#             to_acc_name=TO_COA.account_name,
#             credit=paymentrefund_data['amount'],
#             from_account=From_Bank.coa_id.coa_id,        
#             from_acc_type=From_Bank.coa_id.account_type,
#             from_acc_head=From_Bank.coa_id.account_head,
#             from_acc_subhead=From_Bank.coa_id.account_subhead,
#             from_acc_name=From_Bank.coa_id.account_name,
#             company_id=company_id,
#             customer_id=customer_id,
#             branch_id=branch_id)
#             paymnetmast.save() 
            
#     #endregion Master Transaction Section

#             ca_id=paymentrefund_data["ca_id"]
#             if ca_id is not None:
#                 ca_id=CustomerAdvance.objects.get(ca_id=ca_id)

#                 balance_amount=paymentrefund_data["amount_excess"]
                
#                 print("Amount values are",balance_amount,type(balance_amount))
#                 if balance_amount >=0:
#                     print('Customer Advanced id of else', ca_id)
#                     ca_id.balance_amount= paymentrefund_data["amount_excess"]            
#                     ca_id.save()       
#                     print('Customer Advanced amount updated to ', ca_id.balance_amount)
#                 else:     
#                     print('ca_id', ca_id)              
#                     print('Customer Advanced status is Not updated ')
                
#             else:
#                 print("Balance Amount is Low")

#             serializer = Refund_Serializer(paymentrefund_id)
#             return Response(serializer.data)


# # GET Excess Amount by Customer Id
# @api_view(['GET'])
# def getexcessamountpaymentbycustomerid(request, pk):
#     instance =SalesCustomer.objects.get(pk=pk)
#     serializer =PRCustomerSerializer(instance)
#     return Response(serializer.data) 

# # GET Paymentrefund By Coa ID
# @api_view(['GET'])
# def getpaymentrefundbankbycoaid(request, pk):
#     instance =COA.objects.get(pk=pk)
#     serializer =ChartedAccountPaymentRefundSerializer(instance)
#     return Response(serializer.data)

# @api_view(['GET'])
# def getpaymentbycustomerid(request, pk):
#     instance =SalesCustomer.objects.get(pk=pk)
#     serializer =CustomerPaymentRefundSerializer(instance)
#     return Response(serializer.data) 

# ###############################################################
# #Customer Advanced
# class CustomerAdvanceViewsets(viewsets.ModelViewSet):
#     queryset =CustomerAdvance.objects.all()
#     serializer_class =CustomerAdvancedSerializer
#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction

#     def ValidateDefaults(obj):
#         CustomerAdvanceViewsets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
#         retValue=True
#         if branch_id is None:
#             CustomerAdvanceViewsets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             CustomerAdvanceViewsets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             CustomerAdvanceViewsets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False      
#         return retValue




#     def create(self, request, *args, **kwargs):
#         ca_data_converte= request.data['data']

#         print("#################################################")
#         print(ca_data_converte)
#         print("Customer Format is ",type(ca_data_converte))
#         print("#################################################")
#         ca_data = json.loads(ca_data_converte)
#         print("Converted Format is",type(ca_data))
#         ca_file_data=request.FILES.get('attach_file')
#         print("ca_data",type(ca_file_data))

#         # GET coa_id in Banking and Pass the bank_id Transaction Table and Main Details Table
#         bank=ca_data["coa_id"]
#         From_Bank=Banking.objects.get(coa_id=bank)


#         if(CustomerAdvanceViewsets.ValidateDefaults(ca_data)==False):
#             print(" Ooops!!! Error Occured ",CustomerAdvanceViewsets.logger)
        
#         print(ca_data)


#         #Branch and company null value

#         branch_id=ca_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=ca_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)
            
#         company_year_id=ca_data.get("company_year_id")
#         if company_year_id is not None:
#             company_year_id=Company_Year.objects.get(company_year_id=company_year_id)

#         customer_id=ca_data["customer_id"]
#         if customer_id is not None:
#             customer_id=SalesCustomer.objects.get(customer_id=customer_id)
#         is_bank_transaction="True"
#         print("Bank Transaction", is_bank_transaction)
#         if is_bank_transaction=="True": 

#         #Creating Customer Advance
#             caed_id=CustomerAdvance.objects.create(
#             company_id=company_id,
#             branch_id=branch_id,
#             bank_id=From_Bank,
#             coa_id=COA.objects.get(coa_id=ca_data['coa_id']),
#             customer_id=customer_id,
#             attach_file=ca_file_data,
#             is_bank_transaction=True,
#             gst_treatment=ca_data["gst_treatment"],
#             is_customer_advance_generated=ca_data['is_customer_advance_generated'],
#             gstin_no=ca_data["gstin_no"],
#             supply_place=ca_data["supply_place"],
#             amount_received=ca_data["amount_received"],
#             balance_amount=ca_data["balance_amount"],
#             customer_advance_date=ca_data["customer_advance_date"],
#             customer_advance_ref_no=ca_data["customer_advance_ref_no"],
#             received_via=ca_data["received_via"],
#             status=ca_data["status"],
#             description=ca_data["description"],
#             description_supply=ca_data["description_supply"],
#             bank_charges=ca_data["bank_charges"],
#             payment_serial=ca_data["payment_serial"],
#             tax_rate=ca_data["tax_rate"],
#             tax_name=ca_data["tax_name"],
#             tax_type=ca_data["tax_type"],
#             tax_amount=ca_data["tax_amount"])
#             caed_id.save()
#             if ca_file_data is not None:
#                 file_ext = os.path.splitext(ca_file_data.name)[1]
#                 new_file_path = f'media/CA_{caed_id.ca_id}{file_ext}' 
#                 with open(new_file_path, 'wb+') as destination:
#                     for chunk in ca_file_data.chunks():
#                         destination.write(chunk)
#                 pth = os.path.join(Path(__file__).parent.parent, new_file_path)
#                 print('file is here',pth)
#                 caed_id.attach_file=pth
#                 caed_id.save()
#                 print(caed_id)
# #2 Financial Transaction Prerequisites 
#         ## Credit Transaction 
#         ## SHould be added the amount TO_COA_ID 
#         # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA


#       # Get The COA Table  Account Name is Account Payables and Pass The coa_id in Customer Advance Transaction Table 


# #Commenting  By Shubham
# #region This a transaction without Master Transaction
# # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Database
#         FROM_COA =COA.objects.get(company_id=company_id,account_name="Account Receivables")     
#         cacredittrans=CustomerAdvanceTransaction.objects.create(
#         ca_id=caed_id,
#         coa_id=FROM_COA ,
#         bank_id=From_Bank,
#         company_id=company_id,
#         customer_id=customer_id,
#         branch_id=branch_id,
#         credit=ca_data["amount_received"],
#         status=ca_data["status"],
#         date=ca_data["customer_advance_date"],
#         transaction_module=ca_data["transaction_module"],
#         transaction_type=ca_data["transaction_type"]) 
#         cacredittrans.save()
#         print("CustomerAdvanced_data2",cacredittrans,type(cacredittrans))


#         #CustomerAdvance Debit transaction
      
#         TO_COA= COA.objects.get(coa_id=ca_data["coa_id"] )
#         print(type(TO_COA))
#         cadebittrans=CustomerAdvanceTransaction.objects.create(
#         ca_id=caed_id,
#         coa_id= TO_COA,
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         customer_id=customer_id,
#         debit=ca_data["amount_received"],
#         date=ca_data["customer_advance_date"],
#         status=ca_data["status"],
#         transaction_module=ca_data["transaction_module"],
#         transaction_type=ca_data["transaction_type"]) 
#         cadebittrans.save()
#         print("paymnetrefund_data3",cadebittrans,type(cadebittrans))

# #endregion

# #region MasterTransaction Section
#         TO_COA= COA.objects.get(company_id=company_id,account_name="Account Receivables") 
#         print('""""""""""""',TO_COA)  
#         camast=MasterTransaction.objects.create(
#         L1detail_id=caed_id.ca_id,
#         L1detailstbl_name='Customer Advance',
#         L2detail_id=From_Bank.bank_id,
#         L2detailstbl_name='BANK',
#         main_module='Banking',
#         module='MonenyIN',
#         sub_module='Customer Advanced',
#         transc_deatils='Customer Advanced',
#         banking_module_type=ca_data["transaction_module"],
#         journal_module_type=ca_data["transaction_module"],
#         trans_date=ca_data["customer_advance_date"],
#         trans_status=ca_data["status"],
#         debit=ca_data["amount_received"],
#         to_account=From_Bank.coa_id.coa_id,
#         to_acc_type=From_Bank.coa_id.account_type,
#         to_acc_head=From_Bank.coa_id.account_head,
#         to_acc_subhead=From_Bank.coa_id.account_subhead,
#         to_acc_name=From_Bank.coa_id.account_name,
#         credit=ca_data['amount_received'],
#         from_account=TO_COA.coa_id,
#         from_acc_type=TO_COA.account_type,
#         from_acc_head=TO_COA.account_head,
#         from_acc_subhead=TO_COA.account_head,
#         from_acc_name=TO_COA.account_name,
#         company_id=company_id,
#         customer_id=customer_id,
#         branch_id=branch_id)
#         camast.save()      
        
# #endregion End Master Transaction Section
#         serializer = CustomerAdvancedSerializer(caed_id)
#         return Response(serializer.data)


# # GET CustomerAdvaced By Coa ID
# @api_view(['GET'])
# def getcustomeradvancedbankbycoaid(request, pk):
#     instance =COA.objects.get(pk=pk)
#     serializer =COACustomerAdvancedSerializer(instance)
#     return Response(serializer.data) 

# ##########################################################################
# #Customer Payment

# class CustomerPaymentViewsets(viewsets.ModelViewSet):
#     queryset =CustomerPayment.objects.all()
#     serializer_class =CustomerPaymentSerializer

#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction

#     def ValidateDefaults(obj):
#         CustomerPaymentViewsets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]

#         retValue=True
#         if branch_id is None:
#             CustomerPaymentViewsets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             CustomerPaymentViewsets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             CustomerPaymentViewsets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False      
#         return retValue


#     def create(self, request, *args, **kwargs):
#         cp_data_converte= request.data['data']

#         print("#################################################")
#         print(cp_data_converte)
#         print("Customer Payment Data Format is ",type(cp_data_converte))
#         print("#################################################")
#         # PR Convert Str to Dict Code
#         cp_data = json.loads(cp_data_converte)
#         print("Converted Format is",type(cp_data))

#         cp_file_data=request.FILES.get('attach_file')
#         print("cp_data",type(cp_file_data))

#         # GET coa_id in Banking and Pass the bank_id Transaction Table and Main Details Table
#         bank=cp_data["deposit_to"]
#         print("bank", bank)
#         From_Bank=Banking.objects.get(coa_id=bank)

#         if(CustomerPaymentViewsets.ValidateDefaults(cp_data)==False):
#             print(" Ooops!!! Error Occured ",CustomerPaymentViewsets.logger)
        
#         print(cp_data)
#         #Branch And Company Null Code
#         branch_id=cp_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=cp_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)

#         customer_id=cp_data["customer_id"]
#         if customer_id is not None:
#             customer_id=SalesCustomer.objects.get(customer_id=customer_id)

        
#         company_year_id=cp_data.get("company_year_id")
#         if company_year_id is not None:
#             company_year_id=Company_Year.objects.get(company_year_id=company_year_id)
#         #Creating Customer Payment
#         # transaction_module=cp_data["transaction_module"]
#         # print("transaction module", transaction_module)
#         # if transaction_module=="Customer Payment":  
#         ## If bank transaction is true then this entry will go to the payment receive table
#         is_bank_transaction="True"
#         print("Bank Transaction", is_bank_transaction)
#         if is_bank_transaction=="True": 

#             cped_id=PR.objects.create(
#             company_id=company_id,
#             branch_id=branch_id,
#             bank_id=From_Bank,
#             customer_id=customer_id,
#             pay_status=cp_data["pay_status"],
#             payment_serial=cp_data["payment_serial"],
#             payment_ref_no=cp_data["payment_ref_no"],
#             payment_mode=cp_data["payment_mode"],
#             deposit_to=cp_data["deposit_to"],
#             status=cp_data["status"],
#             is_bank_transaction=True,
#             amount_received=cp_data["amount_received"],
#             bank_charges=cp_data["bank_charges"],
#             payment_date=cp_data["payment_date"],
#             tax_deducted=cp_data["tax_deducted"],
#             tds_tax_account=cp_data["tds_tax_account"],
#             balance_amount=cp_data["balance_amount"],
#             amount_excess=cp_data["amount_excess"],
#             invoice_date=cp_data["invoice_date"],
#             invoice_serial=cp_data["invoice_serial"],
#             invoice_amount=cp_data["invoice_amount"],
#             invoice_id=Invoice.objects.get(invoice_id=cp_data["invoice_id"]),
#             #coa_id=Banking.objects.get(coa_id=cp_data["deposit_to"]),
#             #sub_total=cp_data["sub_total"],
#             amount_due=cp_data["amount_due"],
#             form_type="Customer Payment",
#             attach_file=cp_file_data,
#             notes=cp_data["notes"]) 
#             cped_id.save()
#             if cp_file_data is not None:
#                 file_ext = os.path.splitext(cp_file_data.name)[1]
#                 new_file_path = f'media/CP_{cped_id.pr_id}{file_ext}' 
#                 with open(new_file_path, 'wb+') as destination:
#                     for chunk in cp_file_data.chunks():
#                         destination.write(chunk)
#                 pth = os.path.join(Path(__file__).parent.parent, new_file_path)
#                 print('file is here',pth)
#                 cped_id.attach_file=pth
#                 cped_id.save()    



#             print("record posted in to the PR", cped_id)

#             #2 Financial Transaction Prerequisites 
#             ## Credit Transaction 
#             ## SHould be added the amount TO_COA_ID 
#             # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA


#             # Get The COA Table  Account Name is Account Receivables and Pass The coa_id id Customer Payment Transaction Table 

#             FROM_COA =COA.objects.get(company_id=company_id,account_name="Account Receivables")
#             invoice=Invoice.objects.get(invoice_id=cp_data["invoice_id"])

# #Commenting  By Shubham
# #region This a transaction without Master Transaction
# # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Database  
          



#             #Customer Transction debit transaction
#             #as this is the  debit entry hence the type is amount_received

          
# #endregion

# #region Master Transaction Section 

#             TO_COA= COA.objects.get(company_id=company_id,account_name="Account Receivables")  
#             camast=MasterTransaction.objects.create(
#             L1detail_id=cped_id.pr_id,
#             L1detailstbl_name='salescustomer_pr',
#             L2detail_id=From_Bank.bank_id,
#             L2detailstbl_name='BANK',
#             L3detail_id=invoice.invoice_id,
#             L3detailstbl_name='Invoice',
#             main_module='Banking',
#             module='MoneayIN',
#             sub_module='Customer Payment',
#             transc_deatils='Customer Payment',
#             banking_module_type=cp_data["transaction_module"],
#             journal_module_type='Invoice_Payment',
#             trans_date=cp_data["payment_date"],
#             trans_status=cp_data["status"],
#             debit=cp_data["amount_received"],
#             to_account=From_Bank.coa_id.coa_id,
#             to_acc_type=From_Bank.coa_id.account_type,
#             to_acc_head=From_Bank.coa_id.account_head,
#             to_acc_subhead=From_Bank.coa_id.account_subhead,
#             to_acc_name=From_Bank.coa_id.account_name,
#             credit=cp_data['amount_received'],
#             from_account=TO_COA.coa_id,
#             from_acc_type=TO_COA.account_type,
#             from_acc_head=TO_COA.account_head,
#             from_acc_subhead=TO_COA.account_subhead,
#             from_acc_name=TO_COA.account_name,
#             company_id=company_id,
#             customer_id=customer_id,
#             branch_id=branch_id)
#             camast.save()      
            
# #endregion

# #End MasterTrasaction

#             #If payment is full then payment status will change unpaid to paid in invoice
#             balance_amount=cp_data["balance_amount"]
#             amount_excess=cp_data["amount_excess"]
#             #if amount_due == amount_received:
#             if balance_amount == 0:
#                 invoice_id = Invoice.objects.get(invoice_id=cp_data["invoice_id"])       
#                 print('invoice_id', invoice_id)              
#                 invoice_id.payment_status='paid'
#                 invoice_id.save()
#                 print('invoice status updated to ', invoice_id.payment_status)

#             if amount_excess < 0:
#                 invoice_id = Invoice.objects.get(invoice_id=cp_data["invoice_id"])       
#                 print('invoice_id', invoice_id)              
#                 invoice_id.amount_due = cp_data["balance_amount"]            
#                 invoice_id.save()       
#                 print('invoice amount due updated to ', invoice_id.amount_due)

#             else:
#                 invoice_id = Invoice.objects.get(invoice_id=cp_data["invoice_id"])
#                 print('invoice id of else', invoice_id)
#                 invoice_id.amount_due = cp_data["balance_amount"]            
#                 invoice_id.save()       
#                 print('invoice amount due updated to ', invoice_id.amount_due)
#             serializer = CustomerPaymentSerializer(cped_id)
#             return Response(serializer.data)

# # # GET CustomerPaymentBy Coa ID
# # @api_view(['GET'])
# # def getcustomerpaymentbankbycoaid(request, pk):
# #     instance =COA.objects.get(pk=pk)
# #     #instance =COA.objects.all()
# #     serializer =COACustomerPaymentSerializer(instance)
# #     return Response(serializer.data)  

# # #get all customer payment journal transaction
# # class customerpaymentjournaltransactionList(generics.ListAPIView):
# #     queryset = PR.objects.filter(bank_id__isnull=False)
# #     serializer_class = PaymentTransactionSerializer
# ########################################################################

# #Deposit From Other Account 
# class DFOAViewsets(viewsets.ModelViewSet):
#     queryset =DFOA.objects.all()
#     serializer_class =DFOASerializer
#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction

#     def ValidateDefaults(obj):
#         DFOAViewsets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
#         customer_id=obj["customer_id"]
#         retValue=True
#         if branch_id is None:
#             DFOAViewsets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        


#         if customer_id is None:
#             DFOAViewsets.logger.append("Customer iD is Null Please Provide a Customer ID")
#             retValue= False  

#         if(company_id is  None ):
#             DFOAViewsets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False

#         if(type(company_id!=uuid)):
#             DFOAViewsets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False

#         return retValue

#     def create(self, request, *args, **kwargs):
#         dfoa_data_converte= request.data['data']

#         print("#################################################")
#         print(dfoa_data_converte)
#         print("DFOA Format is ",type(dfoa_data_converte))
#         print("#################################################")
        
#         dfoa_data = json.loads(dfoa_data_converte)
#         print("Converted Format is",type(dfoa_data))

#         dfoa_file_data=request.FILES.get('attach_file')
#         print("dfoa_data",type(dfoa_file_data))


#         # GET coa_id in Banking and Pass the bank_id Transaction Table and Main Details Table
#         bank=dfoa_data["coa_id"]
#         From_Bank=Banking.objects.get(coa_id=bank)



#         if(DFOAViewsets.ValidateDefaults(dfoa_data)==False):
#             print(" Ooops!!! Error Occured ",DFOAViewsets.logger)
        
#         print(dfoa_data)

#         branch_id=dfoa_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=dfoa_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)

#         customer_id=dfoa_data["customer_id"]
#         if customer_id is not None:
#             customer_id=SalesCustomer.objects.get(customer_id=customer_id)
            
#         company_year_id=dfoa_data.get("company_year_id")
#         if company_year_id is not None:
#             company_year_id=Company_Year.objects.get(company_year_id=company_year_id)
        
#         #Creating Customer Payment
#         dfoaed_id=DFOA.objects.create(
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         attach_file=dfoa_file_data,
#         customer_id=customer_id,
#         amount=dfoa_data["amount"],
#         deposit_from_date=dfoa_data["deposit_from_date"] ,
#         deposit_from_ref_no=dfoa_data["deposit_from_ref_no"],
#         from_account=dfoa_data["from_account"],
#         received_via=dfoa_data["received_via"],
#         description=dfoa_data["description"],
#         status=dfoa_data["status"])
#         dfoaed_id.save()
#         if dfoa_file_data is not None:
#             file_ext = os.path.splitext(dfoa_file_data.name)[1]
#             new_file_path = f'media/DFOA_{dfoaed_id.dfoa_id}{file_ext}' 
#             with open(new_file_path, 'wb+') as destination:
#                 for chunk in dfoa_file_data.chunks():
#                     destination.write(chunk)
#             pth = os.path.join(Path(__file__).parent.parent, new_file_path)
#             print('file is here',pth)
#             dfoaed_id.attach_file=pth
#             dfoaed_id.save()
#             print(dfoaed_id)
 

#         #2 Financial Transaction Prerequisites 
#         ## Credit Transaction 
#         ## SHould be added the amount TO_COA_ID 
#         # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA

# #Commenting  By Shubham
# #region This a transaction without Master Transaction
# # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Database 
       
#         FROM_COA= COA.objects.get(coa_id=dfoa_data["from_account"] )
#         dfoacrdittrans=DFOATransaction.objects.create(
#         dfoa_id=dfoaed_id,
#         coa_id= FROM_COA,
#         bank_id=From_Bank,
#         company_id=company_id,
#         customer_id=customer_id,
#         branch_id=branch_id,
#         credit=dfoa_data["amount"],
#         status=dfoa_data["status"],
#         date=dfoa_data["deposit_from_date"],
#         transaction_module=dfoa_data["transaction_module"],
#         transaction_type=dfoa_data["transaction_type"]) 
#         dfoacrdittrans.save()
#         print("DFOA_data2",dfoacrdittrans,type(dfoacrdittrans))


#         #DFOA Transction dedit transaction
#         #as this is the  dedit entry hence the type is amount
#         TO_COA= COA.objects.get(coa_id=dfoa_data["coa_id"] )
#         dfoadebittrans=DFOATransaction.objects.create(
#         dfoa_id=dfoaed_id,
#         coa_id= TO_COA,
#         bank_id=From_Bank,
#         company_id=company_id,
#         branch_id=branch_id,
#         customer_id=customer_id,
#         debit=dfoa_data["amount"], 
#         status=dfoa_data["status"],
#         date=dfoa_data["deposit_from_date"],
#         transaction_module=dfoa_data["transaction_module"],
#         transaction_type=dfoa_data["transaction_type"]) 
#         dfoadebittrans.save()
#         print("DFOA_data3",dfoadebittrans,type(dfoadebittrans))

# #endregion 

# #region Master Trasaction Section

#         TO_COA= COA.objects.get(coa_id=dfoa_data["from_account"] )
#         print('""""""""""""',TO_COA) 
#         dfoadebittrans=MasterTransaction.objects.create(
#         L1detail_id=dfoaed_id.dfoa_id,
#         L1detailstbl_name='DFOA',
#         L2detail_id=From_Bank.bank_id,
#         L2detailstbl_name='BANK',
#         main_module='Banking',
#         module='MonenIN',
#         sub_module='DFOA',
#         transc_deatils='Deposit Form other Account',
#         banking_module_type=dfoa_data["transaction_module"],
#         journal_module_type=dfoa_data["transaction_module"],
#         trans_date=dfoa_data["deposit_from_date"],
#         trans_status=dfoa_data["status"],
#         debit=dfoa_data["amount"],
#         to_account=From_Bank.coa_id.coa_id,
#         to_acc_type=From_Bank.coa_id.account_type,
#         to_acc_head=From_Bank.coa_id.account_head,
#         to_acc_subhead=From_Bank.coa_id.account_subhead,
#         to_acc_name=From_Bank.coa_id.account_name,
#         credit=dfoa_data['amount'],
#         from_account=TO_COA.coa_id,
#         from_acc_type=TO_COA.account_type,
#         from_acc_head=TO_COA.account_head,
#         from_acc_subhead=TO_COA.account_subhead,
#         form_acc_name=TO_COA.account_name,
#         company_id=company_id,
#         customer_id=customer_id,
#         branch_id=branch_id)
#         dfoadebittrans.save() 
       
# #endregion
# #End Of Master Trasaction Section
#         serializer = DFOASerializer(dfoaed_id)
#         return Response(serializer.data)



        
# # GET Deposit by coaid

# @api_view(['GET'])
# def getdepositfrombankbycoaid(request,pk):
#     queryset = COA.objects.get(pk=pk)
#     serializer=COADFOASerializer(queryset)
#     return Response(serializer.data)

# ######################################################################
# # Vendor Advance Views

# class Vendor_AdvancedModelViewSets(viewsets.ModelViewSet):
#     queryset=VendorAdvanced.objects.all()
#     serializer_class=VendorAdvancedSerializer
#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction

#     def ValidateDefaults(obj):
#         Vendor_AdvancedModelViewSets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
#         retValue=True
#         if branch_id is None:
#             Vendor_AdvancedModelViewSets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             Vendor_AdvancedModelViewSets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             Vendor_AdvancedModelViewSets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False      
#         return retValue

#     def create(self, request, *args, **kwargs):
#         vendor_advanced_data = request.data

#         # GET coa_id in Banking and Pass the bank_id Transaction Table and Main Details Table
#         bank=vendor_advanced_data["coa_id"]
#         From_Bank=Banking.objects.get(coa_id=bank)


#         if(Vendor_AdvancedModelViewSets.ValidateDefaults(vendor_advanced_data)==False):
#             print(" Ooops!!! Error Occured ",Vendor_AdvancedModelViewSets.logger)
        
#         print(vendor_advanced_data)

#         branch_id=vendor_advanced_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=vendor_advanced_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)
        
#         vendor_id=vendor_advanced_data["vendor_id"]
#         if vendor_id is not None:
#             vendor_id=Vendor.objects.get(vendor_id=vendor_id)
            
#         company_year_id=vendor_advanced_data.get("company_year_id")
#         if company_year_id is not None:
#             company_year_id=Company_Year.objects.get(company_year_id=company_year_id)
        	
#             # Create Vendor Advanced
            
#         is_bank_transaction="True"
#         print("Bank Transaction", is_bank_transaction)
#         if is_bank_transaction == 'True':
            
#          # Create Vendor Advanced    
#             va_id=VendorAdvanced.objects.create(
#             is_vendor_advance_generated=vendor_advanced_data["is_vendor_advance_generated"],
#             company_id=company_id,
#             bank_id=From_Bank,      
#             branch_id=branch_id,
#             vendor_id=vendor_id,
#             is_bank_transaction=True,
#             status=vendor_advanced_data["status"],
#         #  deposit_to=vendor_advanced_data["deposit_to"],            
#             gst_treatment=vendor_advanced_data["gst_treatment"],
#             vendor_gstin=vendor_advanced_data["vendor_gstin"],
#             source_place=vendor_advanced_data["source_place"],
#             destination_place=vendor_advanced_data["destination_place"],
#             amount=vendor_advanced_data["amount"],
#             payment_serial=vendor_advanced_data["payment_serial"],
#             balance_amount=vendor_advanced_data['amount'],
#             vendor_advance_ref_no=vendor_advanced_data["vendor_advance_ref_no"],
#             vendor_advance_date=vendor_advanced_data["vendor_advance_date"],
#             paid_via=vendor_advanced_data["paid_via"],
#             description=vendor_advanced_data["description"],
#             description_supply=vendor_advanced_data["description_supply"],
#             tax_rate=vendor_advanced_data["tax_rate"],
#             tax_name=vendor_advanced_data["tax_name"],  
#             tax_type=vendor_advanced_data["tax_type"],
#             tax_amount=vendor_advanced_data["tax_amount"], 
#             reverse_charge=vendor_advanced_data["reverse_charge"])
#             va_id.save()
#             print("vendor_advanced_created",va_id,type(va_id))

#             #2 Financial Transaction Prerequisites 
#             ## Credit Transaction 
#             ## SHould be added the amount TO_COA_ID 
#             # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA

#             FROM_COA=COA.objects.get(coa_id=vendor_advanced_data["coa_id"])

#     #Commenting  By Shubham
#     #region This a transaction without Master Transaction
#     # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Database

#             Vendor_AdvancecreditTransaction=VendorAdvancedTransaction.objects.create(
#             va_id=va_id,
#             coa_id=FROM_COA,
#             bank_id=From_Bank,
#             company_id=company_id,      
#             branch_id=branch_id,   
#             vendor_id=Vendor.objects.get(vendor_id=vendor_advanced_data["vendor_id"]),
#             credit=vendor_advanced_data["amount"],
#             transaction_module=vendor_advanced_data["transaction_module"],
#             date=vendor_advanced_data["vendor_advance_date"],
#             status=vendor_advanced_data["status"],
#             transaction_type=vendor_advanced_data["transaction_type"])
#             Vendor_AdvancecreditTransaction.save()
#             print("vendor_advanced_items",Vendor_AdvancecreditTransaction,type(Vendor_AdvancecreditTransaction))



#             # Vendor advance Debit Trasaction 

#             # Get The COA Table  Account Name is Prepaid Expensesand Pass The coa_id id Vendor Advance Transaction Table 

#             TO_COA= COA.objects.get(company_id=company_id,account_name="Account Payables")     
#             Vendor_AdvancedebitTransaction=VendorAdvancedTransaction.objects.create(
#             va_id=va_id,
#             coa_id=TO_COA,
#             bank_id=From_Bank,
#             company_id=company_id,
#             branch_id=branch_id,
#             vendor_id=Vendor.objects.get(vendor_id=vendor_advanced_data["vendor_id"]),
#             debit=vendor_advanced_data["amount"],
#             transaction_module=vendor_advanced_data["transaction_module"],
#             transaction_type=vendor_advanced_data["transaction_type"],
#             date=vendor_advanced_data["vendor_advance_date"],
#             status=vendor_advanced_data["status"])
#             Vendor_AdvancedebitTransaction.save()
#             print("vendor advanced created",Vendor_AdvancedebitTransaction,type(Vendor_AdvancedebitTransaction))
#     #endregion

#     #region Master Transaction Section

#             TO_COA= COA.objects.get(company_id=company_id,account_name="Account Payables")     
#             print('""""""""""""',TO_COA)  
#             vamast=MasterTransaction.objects.create(
#             L1detail_id=va_id.va_id,
#             L1detailstbl_name='VendorAdvanced',
#             L2detail_id=From_Bank.bank_id,
#             L2detailstbl_name='BANK',
#             main_module='Banking',
#             module='MonenyOut',
#             sub_module='VendorAdvanced',
#             transc_deatils='Vendor Advanced',
#             banking_module_type=vendor_advanced_data["transaction_module"],
#             journal_module_type=vendor_advanced_data["transaction_module"],
#             trans_date=vendor_advanced_data["vendor_advance_date"],
#             trans_status=vendor_advanced_data["status"],
#             debit=vendor_advanced_data["amount"],
#             to_account=TO_COA.coa_id,
#             to_acc_type=TO_COA.account_type,
#             to_acc_head=TO_COA.account_head,
#             to_acc_subhead=TO_COA.account_subhead,
#             credit=vendor_advanced_data['amount'],
#             from_account=From_Bank.coa_id.coa_id,        
#             from_acc_type=From_Bank.coa_id.account_type,
#             from_acc_head=From_Bank.coa_id.account_head,
#             from_acc_subhead=From_Bank.coa_id.account_subhead,
#             company_id=company_id,
#             vendor_id=vendor_id,
#             branch_id=branch_id)
#             vamast.save() 
        
#     #endregion
#     #End Master Transaction Section

#             serializer =VendorAdvancedSerializer(va_id)         
#             return Response(serializer.data)
    
#  #Vendoe Advanced Refund New from
 
# class Vendor_AdvancedRefund_newViewSets(viewsets.ModelViewSet):
#     queryset=VendorAdvanced.objects.all()
#     serializer_class=VendorAdvancedSerializer
#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction

#     def ValidateDefaults(obj):
#         Vendor_AdvancedModelViewSets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
#         retValue=True
#         if branch_id is None:
#             Vendor_AdvancedModelViewSets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             Vendor_AdvancedModelViewSets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             Vendor_AdvancedModelViewSets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False      
#         return retValue

#     def create(self, request, *args, **kwargs):
#         vendor_advanced_data = request.data

#         # GET coa_id in Banking and Pass the bank_id Transaction Table and Main Details Table
#         bank=vendor_advanced_data["coa_id"]
#         From_Bank=Banking.objects.get(coa_id=bank)


#         if(Vendor_AdvancedModelViewSets.ValidateDefaults(vendor_advanced_data)==False):
#             print(" Ooops!!! Error Occured ",Vendor_AdvancedModelViewSets.logger)
        
#         print(vendor_advanced_data)

#         branch_id=vendor_advanced_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=vendor_advanced_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)
        
#         vendor_id=vendor_advanced_data["vendor_id"]
#         if vendor_id is not None:
#             vendor_id=Vendor.objects.get(vendor_id=vendor_id)
            
#         company_year_id=vendor_advanced_data.get("company_year_id")
#         if company_year_id is not None:
#             company_year_id=Company_Year.objects.get(company_year_id=company_year_id)
       
			
# 		# Create Vendor Advanced
		
#         va_id=VendorAdvanced.objects.create(
#         is_vendor_advance_generated=vendor_advanced_data["is_vendor_advance_generated"],
#         company_id=company_id,
#         bank_id=From_Bank,      
#         branch_id=branch_id,
#         vendor_id=vendor_id,
#         status=vendor_advanced_data["status"],
#       #  deposit_to=vendor_advanced_data["deposit_to"],            
#         gst_treatment=vendor_advanced_data["gst_treatment"],
#         vendor_gstin=vendor_advanced_data["vendor_gstin"],
#         source_place=vendor_advanced_data["source_place"],
#         destination_place=vendor_advanced_data["destination_place"],
#         amount=vendor_advanced_data["amount"],
#         payment_serial=vendor_advanced_data["payment_serial"],
#         balance_amount=vendor_advanced_data['amount'],
#         vendor_advance_ref_no=vendor_advanced_data["vendor_advance_ref_no"],
#         vendor_advance_date=vendor_advanced_data["vendor_advance_date"],
#         paid_via=vendor_advanced_data["paid_via"],
#         description=vendor_advanced_data["description"],
#         description_supply=vendor_advanced_data["description_supply"],
#         tax_rate=vendor_advanced_data["tax_rate"],
#         tax_name=vendor_advanced_data["tax_name"],  
#         tax_type=vendor_advanced_data["tax_type"],
#         tax_amount=vendor_advanced_data["tax_amount"], 
#         reverse_charge=vendor_advanced_data["reverse_charge"])
#         va_id.save()
#         print("vendor_advanced_created",va_id,type(va_id))

#          #2 Financial Transaction Prerequisites 
#         ## Credit Transaction 
#         ## SHould be added the amount TO_COA_ID 
#         # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA

#         FROM_COA=COA.objects.get(coa_id=vendor_advanced_data["coa_id"])

# #Commenting  By Shubham
# #region This a transaction without Master Transaction
# # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Database

#         Vendor_AdvancecreditTransaction=VendorAdvancedTransaction.objects.create(
#         va_id=va_id,
#         coa_id=FROM_COA,
#         bank_id=From_Bank,
#         company_id=company_id,      
#         branch_id=branch_id,   
#         vendor_id=Vendor.objects.get(vendor_id=vendor_advanced_data["vendor_id"]),
#         credit=vendor_advanced_data["amount"],
#         transaction_module=vendor_advanced_data["transaction_module"],
#         date=vendor_advanced_data["vendor_advance_date"],
#         status=vendor_advanced_data["status"],
#         transaction_type=vendor_advanced_data["transaction_type"])
#         Vendor_AdvancecreditTransaction.save()
#         print("vendor_advanced_items",Vendor_AdvancecreditTransaction,type(Vendor_AdvancecreditTransaction))



#         # Vendor advance Debit Trasaction 

#         # Get The COA Table  Account Name is Prepaid Expensesand Pass The coa_id id Vendor Advance Transaction Table 

#         TO_COA= COA.objects.get(company_id=company_id,account_name="Account Payables")     
#         Vendor_AdvancedebitTransaction=VendorAdvancedTransaction.objects.create(
#         va_id=va_id,
#         coa_id=TO_COA,
#         bank_id=From_Bank,
#         company_id=company_id,
#         branch_id=branch_id,
#         vendor_id=Vendor.objects.get(vendor_id=vendor_advanced_data["vendor_id"]),
#         debit=vendor_advanced_data["amount"],
#         transaction_module=vendor_advanced_data["transaction_module"],
#         transaction_type=vendor_advanced_data["transaction_type"],
#         date=vendor_advanced_data["vendor_advance_date"],
#         status=vendor_advanced_data["status"])
#         Vendor_AdvancedebitTransaction.save()
#         print("vendor advanced created",Vendor_AdvancedebitTransaction,type(Vendor_AdvancedebitTransaction))
# #endregion

# #region Master Transaction Section

#         TO_COA= COA.objects.get(company_id=company_id,account_name="Account Payables")     
#         print('""""""""""""',TO_COA)  
#         vamast=MasterTransaction.objects.create(
#         L1detail_id=va_id.va_id,
#         L1detailstbl_name='VendorAdvanced',
#         L2detail_id=From_Bank.bank_id,
#         L2detailstbl_name='BANK',
#         main_module='Banking',
#         module='MonenyOut',
#         sub_module='VendorAdvanced',
#         transc_deatils='Vendor Advanced',
#         banking_module_type=vendor_advanced_data["transaction_module"],
#         journal_module_type=vendor_advanced_data["transaction_module"],
#         trans_date=vendor_advanced_data["vendor_advance_date"],
#         trans_status=vendor_advanced_data["status"],
#         debit=vendor_advanced_data["amount"],
#         to_account=TO_COA.coa_id,
#         to_acc_type=TO_COA.account_type,
#         to_acc_head=TO_COA.account_head,
#         to_acc_subhead=TO_COA.account_subhead,
#         credit=vendor_advanced_data['amount'],
#         from_account=From_Bank.coa_id.coa_id,        
#         from_acc_type=From_Bank.coa_id.account_type,
#         from_acc_head=From_Bank.coa_id.account_head,
#         from_acc_subhead=From_Bank.coa_id.account_subhead,
#         company_id=company_id,
#         vendor_id=vendor_id,
#         branch_id=branch_id)
#         vamast.save() 
       
# #endregion
# #End Master Transaction Section

#         serializer =VendorAdvancedSerializer(va_id)         
#         return Response(serializer.data)
        
           
        
# # code for vendor advance by coaid

# @api_view(['GET'])
# def get_getvendoradvancedbankbycoaid(request,pk):
#     queryset = COA.objects.get(pk=pk)
#     serializer=COASerializer(queryset)
#     return Response(serializer.data)
	
# ###########################################################
# class OwnerdrawingModelViewSets(viewsets.ModelViewSet):
#     queryset=OwnerDrawing.objects.all()
#     serializer_class=OwnerDrawingSerializer
#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction
#     def ValidateDefaults(obj):
#         OwnerdrawingModelViewSets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
#         retValue=True
#         if branch_id is None:
#             OwnerdrawingModelViewSets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             OwnerdrawingModelViewSets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             OwnerdrawingModelViewSets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False      
#         return retValue

#     def create(self, request, *args, **kwargs):
#         #ownerdrawing_data = request.data

#         od_data_converte= request.data['data']

#         print(od_data_converte)
#         print("ownerdrawing_data Format is ",type(od_data_converte))
#         ownerdrawing_data = json.loads(od_data_converte)
#         print("Converted Format is",type(ownerdrawing_data))

#         od_file_data=request.FILES.get('attach_file')
#         print("ownerdrawing_data",type(od_file_data))


#         # GET coa_id in Banking and Pass the bank_id Transaction Table and Main Details Table
#         bank=ownerdrawing_data["coa_id"]
#         From_Bank=Banking.objects.get(coa_id=bank)

#         if(OwnerdrawingModelViewSets.ValidateDefaults(ownerdrawing_data)==False):
#             print(" Ooops!!! Error Occured ",OwnerdrawingModelViewSets.logger)
        
#         print(ownerdrawing_data)
#         #What if this ID is null , 

#         branch_id=ownerdrawing_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=ownerdrawing_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)
            
#         company_year_id=ownerdrawing_data.get("company_year_id")
#         if company_year_id is not None:
#             company_year_id=Company_Year.objects.get(company_year_id=company_year_id)

#         #Create Ownerdrawing	
#         ownerdrawing_id=OwnerDrawing.objects.create(
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         status=ownerdrawing_data["status"],
#         to_account=ownerdrawing_data["to_account"],
#         amount=ownerdrawing_data["amount"],
#         attach_file=od_file_data,      
#         owners_drawing_date=ownerdrawing_data["owners_drawing_date"],
#         owners_drawing_ref_no=ownerdrawing_data["owners_drawing_ref_no"],
#         description=ownerdrawing_data["description"])
#         ownerdrawing_id.save()
#         print("ownerdrawing_created",ownerdrawing_id)

#         if od_file_data is not None:
#             file_ext = os.path.splitext(od_file_data.name)[1]
#             new_file_path = f'media/OwnerDrawing{ownerdrawing_id.ownerdrawing_id}{file_ext}' 
#             with open(new_file_path, 'wb+') as destination:
#                 for chunk in od_file_data.chunks():
#                     destination.write(chunk)
#             pth = os.path.join(Path(__file__).parent.parent, new_file_path)
#             print('file is here',pth)
#             ownerdrawing_id.attach_file=pth
#             ownerdrawing_id.save()


#        #2 Financial Transaction Prerequisites 
#         ## Credit Transaction 
#         ## SHould be added the amount TO_COA_ID 
#         # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA


#         FROM_COA=COA.objects.get(coa_id=ownerdrawing_data["coa_id"])


# #Commenting  By Shubham
# #region This a transaction without Master Transaction
# # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Database

#         odcreditTransaction=OwnerDrawingTransaction.objects.create(
#         ownerdrawing_id=ownerdrawing_id,
#         coa_id=FROM_COA,      
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         transaction_type=ownerdrawing_data["transaction_type"],
#         transaction_module=ownerdrawing_data["transaction_module"],
#         date=ownerdrawing_data["owners_drawing_date"],
#         status=ownerdrawing_data["status"],
#         credit=ownerdrawing_data["amount"],
#         type="Itemized")
#         odcreditTransaction.save()
#         print("Ownerdrawing",odcreditTransaction,type(odcreditTransaction))


#         #TO Owner Drawing Debit Transaction


#         To_COA=COA.objects.get(coa_id=ownerdrawing_data["to_account"])
#         OddebitTransaction=OwnerDrawingTransaction.objects.create(
#         ownerdrawing_id=ownerdrawing_id,
#         coa_id=To_COA,
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         transaction_type=ownerdrawing_data["transaction_type"],
#         transaction_module=ownerdrawing_data["transaction_module"],
#         date=ownerdrawing_data["owners_drawing_date"],
#         status=ownerdrawing_data["status"],
#         debit=ownerdrawing_data["amount"])
#         OddebitTransaction.save()
#         print("Ownerdrawing",OddebitTransaction,type(OddebitTransaction)) 

# #endregion

# #region Master Transaction Section  Ownwer Drawing
#         TO_COA = COA.objects.get(coa_id=ownerdrawing_data["to_account"])
#         print('""""""""""""',TO_COA)  
#         odcreditTransaction=MasterTransaction.objects.create(
#         L1detail_id=ownerdrawing_id.ownerdrawing_id,
#         L1detailstbl_name='OwnerDrawing',
#         L2detail_id=From_Bank.bank_id,
#         L2detailstbl_name='BANK',
#         main_module='Banking',
#         module='MonenyOut',
#         sub_module='OwnerDrawing',
#         transc_deatils='Owner Drawing',
#         banking_module_type=ownerdrawing_data["transaction_module"],
#         journal_module_type=ownerdrawing_data["transaction_module"],
#         trans_date=ownerdrawing_data["owners_drawing_date"],
#         trans_status=ownerdrawing_data["status"],
#         debit=ownerdrawing_data["amount"],
#         to_account=TO_COA.coa_id,
#         to_acc_type=TO_COA.account_type,
#         to_acc_head=TO_COA.account_head,
#         to_acc_subhead=TO_COA.account_subhead,
#         to_acc_name=TO_COA.account_name,
#         credit=ownerdrawing_data['amount'],
#         from_account=From_Bank.coa_id.coa_id,        
#         from_acc_type=From_Bank.coa_id.account_type,
#         from_acc_head=From_Bank.coa_id.account_head,
#         from_acc_subhead=From_Bank.coa_id.account_subhead,
#         from_acc_name=From_Bank.coa_id.account_name,
#         company_id=company_id,
#         branch_id=branch_id)
#         odcreditTransaction.save() 
        
# #endregion
# #END Master Transaction Section Ownere Drawing

#         serializer =OwnerDrawingSerializer(ownerdrawing_id)         
#         return Response(serializer.data)
	
#  # code for get owner drawing by coaid

# @api_view(['GET'])
# def get_getownerdrawingsbankbycoaid(request,pk):
#     queryset = COA.objects.get(pk=pk)
#     serializer=COAForOwnerDrawingSerializer(queryset)
#     return Response(serializer.data)
# ######################################################################

# #CreditNoteRefund
	  
# # CNRefund view
# class CNRefundModelViewSets(viewsets.ModelViewSet):
#     queryset=RefundMaster.objects.all()
#     serializer_class=Refund_Serializer
#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction
#     def ValidateDefaults(obj):
#         CNRefundModelViewSets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
#         customer_id=obj["customer_id"]
#         cn_id=obj["cn_id"]
#         retValue=True
#         if customer_id is None:
#             CNRefundModelViewSets.logger.append("Customer iD is Null Please Provide a Customer ID")
#             retValue= False        
#         if branch_id is None:
#             CNRefundModelViewSets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             CNRefundModelViewSets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             CNRefundModelViewSets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False
#         if(type(cn_id!=uuid)):
#             CNRefundModelViewSets.logger.append("creditnote ID is not a Valid UUID Please Provide a valid creditnote ID ")
#             retValue= False 

#         return retValue

#     def create(self, request, *args, **kwargs):
#         Cnrefund_data = request.data

#         # GET coa_id in Banking and Pass the bank_id Transaction Table and Main Details Table
#         bank=Cnrefund_data["coa_id"]
#         From_Bank=Banking.objects.get(coa_id=bank)


#         if(CNRefundModelViewSets.ValidateDefaults(Cnrefund_data)==False):
#             print(" Ooops!!! Error Occured ",CNRefundModelViewSets.logger)
            
#         print(Cnrefund_data)
#             #What if this ID is null , 

#         branch_id=Cnrefund_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=Cnrefund_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)
        
#         customer_id=Cnrefund_data["customer_id"]
#         if customer_id is not None:
#             customer_id=SalesCustomer.objects.get(customer_id=customer_id)
            
#         company_year_id=Cnrefund_data.get("company_year_id")
#         if company_year_id is not None:
#             company_year_id=Company_Year.objects.get(company_year_id=company_year_id)

#         creditnote_id=Cnrefund_data["cn_id"]
#         print("cnid",creditnote_id,type(creditnote_id))
#         is_bank_transaction="True"
#         print("Bank Transaction", is_bank_transaction)
#         if is_bank_transaction=="True": 

#             cnrefund_id=RefundMaster.objects.create(
#                 company_id=company_id,
#                 branch_id=branch_id,
#                 bank_id=From_Bank,
#                 customer_id=customer_id,
#                 refrence_id=creditnote_id,
#                 coa_id=COA.objects.get(coa_id=Cnrefund_data["coa_id"]),
#                 refund_date=Cnrefund_data["refund_on"],
#                 is_cn_refund_generated=Cnrefund_data["is_cn_refund_generated"],
#                 status=Cnrefund_data["status"],
#                 is_bank_transaction=True,
#                 refund_ref_no=Cnrefund_data["refund_ref_no"],
#                 refund_balance_amount=Cnrefund_data["refund_balance_amount"],
#                 amount=Cnrefund_data["amount"],
#                 serial_ref=Cnrefund_data["cn_serial"],
#                 amount_ref=Cnrefund_data["cn_amount"],
#                 payment_mode=Cnrefund_data["payment_mode"],
#                 description=Cnrefund_data["description"])
#             cnrefund_id.save()
#             print("Cnrefund_created",cnrefund_id,type(cnrefund_id))



#          #2 Financial Transaction Prerequisites 
#         ## Credit Transaction 
#         ## SHould be added the amount TO_COA_ID 
#         # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA

        
# #Commenting  By Shubham
# #region This a transaction without Master Transaction
# # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Database
        
#         FROM_COA=COA.objects.get(coa_id=Cnrefund_data["coa_id"])
#         CNRcreditTransaction=CreditNoteRefundTransaction.objects.create(
#         rm_id=cnrefund_id,
#         coa_id=FROM_COA,
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         customer_id=customer_id,
#         credit=Cnrefund_data["amount"],
#         transaction_type=Cnrefund_data["transaction_type"],
#         date=Cnrefund_data["refund_on"],
#         status=Cnrefund_data["status"],
#         transaction_module=Cnrefund_data["transaction_module"],)
#         CNRcreditTransaction.save()
#         print("cn_refund",CNRcreditTransaction,type(CNRcreditTransaction))

#         #Create Debit Transaction
#         TO_COA= COA.objects.get(company_id=company_id,account_name="Account Receivables")       
#         CNRdebitTransaction=CreditNoteRefundTransaction.objects.create(
#         rm_id=cnrefund_id,
#         coa_id=TO_COA,
#         company_id=company_id,
#         branch_id=branch_id,
#         customer_id=customer_id,
#         bank_id=From_Bank,
#         transaction_type=Cnrefund_data["transaction_type"],
#         transaction_module=Cnrefund_data["transaction_module"],
#         date=Cnrefund_data["refund_on"],
#         status=Cnrefund_data["status"],
#         debit=Cnrefund_data["amount"])
#         CNRdebitTransaction.save()
#         print("cn_refund",CNRdebitTransaction,type(CNRdebitTransaction))
# #endregion

# #region Master Transaction Section

#         TO_COA =COA.objects.get(company_id=company_id,account_name="Account Receivables")
#         print('""""""""""""',TO_COA)  
#         CNRmast=MasterTransaction.objects.create(
#         L1detail_id=cnrefund_id.rm_id,
#         L1detailstbl_name='RefundMaster',
#         L2detail_id=From_Bank.bank_id,
#         L2detailstbl_name='BANK',
#         L3detail_id=creditnote_id,
#         L3detailstbl_name='Credit Note',
#         main_module='Banking',
#         module='MonenyOut',
#         sub_module='CreditNoteRefund',
#         transc_deatils='Credit Note Refund',
#         banking_module_type=Cnrefund_data["transaction_module"],
#         journal_module_type='Refund',
#         trans_date=Cnrefund_data["refund_on"],
#         trans_status=Cnrefund_data["status"],
#         debit=Cnrefund_data["amount"],
#         to_account=TO_COA.coa_id,
#         to_acc_type=TO_COA.account_type,
#         to_acc_head=TO_COA.account_head,
#         to_acc_subhead=TO_COA.account_subhead,
#         to_acc_name=TO_COA.account_name,
#         credit=Cnrefund_data['amount'],
#         from_account=From_Bank.coa_id.coa_id,        
#         from_acc_type=From_Bank.coa_id.account_type,
#         from_acc_head=From_Bank.coa_id.account_head,
#         from_acc_subhead=From_Bank.coa_id.account_subhead,
#         from_acc_name=From_Bank.coa_id.account_name,
#         company_id=company_id,
#         customer_id=customer_id,
#         branch_id=branch_id)
#         CNRmast.save() 

# #endregion

# #End Master Transaction Section Credit Note refund

#         cn_id=Cnrefund_data["cn_id"]
#         if cn_id is not None:
#             cn_id=CreditNote.objects.get(cn_id=cn_id)

#             balance_amount=Cnrefund_data["refund_balance_amount"]
#             print("Amount values are",balance_amount,type(balance_amount))
#             if balance_amount == 0:
#             # cn_id =cn_id      
#                 print('cn_id', cn_id)              
#                 cn_id.status='Closed'
#                 cn_id.save()
#                 print('creditnote status updated to ', cn_id.status)
           
#             elif balance_amount >= 0:
#             # cn_id = cn_id
#                 print('credit note id of else', cn_id)
#                 cn_id.balance_amount= Cnrefund_data["refund_balance_amount"]            
#                 cn_id.save()       
#                 print('credinote amount due updated to ', cn_id.balance_amount)
#             else:
#             # cn_id =cn_id      
#                 print('cn_id', cn_id)              
#                 cn_id.status='open'
#                 cn_id.save()
#                 print('creditnote status updated to ', cn_id.status)
        
        
#         serializer =Refund_Serializer(cnrefund_id)
#         return Response(serializer.data)
    
# # credit note refund bank by coaid

# @api_view(['GET'])
# def getcreditnoterefundbankbycoaid(request,pk):
#    queryset = COA.objects.get(pk=pk)
#    serializer=CoaForCNRTSerializer(queryset)
#    return Response(serializer.data)
   

# # GET CreditNote by Customer Id
# @api_view(['GET'])
# def getcreditnotebycustomerid(request, pk):
#     instance =SalesCustomer.objects.get(pk=pk)
#     serializer =GETCreditNoteCustomerSerializer(instance)
#     return Response(serializer.data) 

# # GET CreditNote CN_Status by Customer Id
# @api_view(['GET'])
# def getcnstatusopenbycustomer(request, pk):
#     instance =SalesCustomer.objects.get(pk=pk)
#     serializer =CNStatusCustomerSerializer(instance)
#     return Response(serializer.data) 


# #######################################################


# #Other Income View Sets

# class OtherIncomeModelViewSets(viewsets.ModelViewSet):
#     queryset=OtherIncome.objects.all()
#     serializer_class=OtherIncomeSerializer

#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction
#     def ValidateDefaults(obj):
#         OtherIncomeModelViewSets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
#         retValue=True
#         if branch_id is None:
#             OtherIncomeModelViewSets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             OtherIncomeModelViewSets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             OtherIncomeModelViewSets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False      
#         return retValue

#     def create(self, request, *args, **kwargs):
#         otherincome_data_converte= request.data['data']

#         print("#################################################")
#         print(otherincome_data_converte)
#         print("otherincome Format is ",type(otherincome_data_converte))
#         print("#################################################")
#         otherincome_data = json.loads(otherincome_data_converte)
#         print("Converted Format is",type(otherincome_data))

#         otherincome_file_data=request.FILES.get('attach_file')
#         print("otherincome_data",type(otherincome_file_data))


#         # GET coa_id in Banking and Pass the bank_id Transaction Table and Main Details Table
#         bank=otherincome_data["coa_id"]
#         From_Bank=Banking.objects.get(coa_id=bank)


#         if(OtherIncomeModelViewSets.ValidateDefaults(otherincome_data)==False):
#             print(" Ooops!!! Error Occured ",OtherIncomeModelViewSets.logger)
            
#         print(otherincome_data)
#             #What if this ID is null , 

#         branch_id=otherincome_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=otherincome_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)
            
        
        



       
#         # create OtherIncome
		
#         otherincome_id=OtherIncome.objects.create(
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         attach_file=otherincome_file_data,
#         amount=otherincome_data["amount"],
#         status=otherincome_data["status"],
#         from_account=otherincome_data["from_account"],
#         description=otherincome_data["description"],
#         other_income_date=otherincome_data["other_income_date"],
#         other_income_ref_no=otherincome_data["other_income_ref_no"], 
#         received_via=otherincome_data["received_via"])
#         otherincome_id.save()

#         if otherincome_file_data is not None:
#             file_ext = os.path.splitext(otherincome_file_data.name)[1]
#             new_file_path = f'media/OtherIncome_{otherincome_id.oi_id}{file_ext}' 
#             with open(new_file_path, 'wb+') as destination:
#                 for chunk in otherincome_file_data.chunks():
#                     destination.write(chunk)
#             pth = os.path.join(Path(__file__).parent.parent, new_file_path)
#             print('file is here',pth)
#             otherincome_id.attach_file=pth
#             otherincome_id.save()
#             print("otherincome_created",otherincome_id,type(otherincome_id))

#        #2 Financial Transaction Prerequisites 
#         ## Credit Transaction 
#         ## SHould be added the amount TO_COA_ID 
#         # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA

#         FROM_COA=COA.objects.get(coa_id=otherincome_data["from_account"])


        
# #Commenting  By Shubham
# #region This a transaction without Master Transaction
# # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Database

#         oicredittransaction=OtherIncomeTransaction.objects.create(
#         oi_id=otherincome_id,
#         coa_id=FROM_COA,
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         transaction_module=otherincome_data["transaction_module"],
#         status=otherincome_data["status"],
#         transaction_type=otherincome_data["transaction_type"],
#         date=otherincome_data["other_income_date"],
#         credit=otherincome_data["amount"],) 
#         oicredittransaction.save()  
#         print("other income",oicredittransaction,type(oicredittransaction))


#         #Debit Transaction OtherIncome

#         TO_COA=COA.objects.get(coa_id=otherincome_data["coa_id"])
#         oidebittransaction=OtherIncomeTransaction.objects.create(
#         oi_id=otherincome_id,
#         coa_id=TO_COA,
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         transaction_module=otherincome_data["transaction_module"],
#         status=otherincome_data["status"],
#         date=otherincome_data["other_income_date"],
#         transaction_type=otherincome_data["transaction_type"],
#         debit=otherincome_data["amount"],)
#         oidebittransaction.save()
#         print("other income",oidebittransaction,type(oidebittransaction))

# #endregion 
# #region Master Transaction Section

#         TO_COA=COA.objects.get(coa_id=otherincome_data["from_account"])
#         oimast=MasterTransaction.objects.create(
#         L1detail_id=otherincome_id.oi_id,
#         L1detailstbl_name='OtherIncome',
#         L2detail_id=From_Bank.bank_id,
#         L2detailstbl_name='BANK',
#         main_module='Banking',
#         module='MonenyIN',
#         sub_module='OtherIncome',
#         transc_deatils='OtherIncome',
#         banking_module_type=otherincome_data["transaction_module"],
#         journal_module_type=otherincome_data["transaction_module"],
#         trans_date=otherincome_data["other_income_date"],
#         trans_status=otherincome_data["status"],
#         debit=otherincome_data["amount"],
#         to_account=From_Bank.coa_id.coa_id,
#         to_acc_type=From_Bank.coa_id.account_type,
#         to_acc_head=From_Bank.coa_id.account_head,
#         to_acc_subhead=From_Bank.coa_id.account_subhead,
#         to_acc_name=From_Bank.coa_id.account_name,
#         credit=otherincome_data['amount'],
#         from_account=TO_COA.coa_id,
#         from_acc_type=TO_COA.account_type,
#         from_acc_head=TO_COA.account_head,
#         from_acc_subhead=TO_COA.account_subhead,
#         from_acc_name=TO_COA.account_name,
#         company_id=company_id,
#         branch_id=branch_id)
#         oimast.save() 
# #endregion
# #End of Master Transaction
#         serializer=OtherIncomeSerializer(otherincome_id)      
#         return Response(serializer.data)

# # OtherIncome by coaid

# @api_view(['GET'])
# def getotherincomebankbycoaid(request,pk):
#    queryset = COA.objects.get(pk=pk)
#    serializer=COAOISerializer(queryset)
#    return Response(serializer.data)


# ################################################################

# # ExpenseRefund
# class ExpRefundModelViewSets(viewsets.ModelViewSet):
#     queryset=ExpenseRefund.objects.all()
#     serializer_class=ExpenseRefundSerializer
#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction
#     def ValidateDefaults(obj):
#         ExpRefundModelViewSets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
#         retValue=True
#         if branch_id is None:
#             ExpRefundModelViewSets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             ExpRefundModelViewSets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             ExpRefundModelViewSets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False 
#         if(type(branch_id!=uuid)):
#             ExpRefundModelViewSets.logger.append("branch ID is not a Valid UUID Please Provide a valid branch ID ")
#             retValue= False      
#         return retValue

#     def create(self, request, *args, **kwargs):
#         exp_data_converte= request.data['data']

#         print("#################################################")
#         print(exp_data_converte)
#         print("Expennse Refund Data Format is ",type(exp_data_converte))
#         print("#################################################")
        
#         exp_data = json.loads(exp_data_converte)
#         print("Converted Format is",type(exp_data))

#         exp_file_data=request.FILES.get('attach_file')
#         print("exp_data",type(exp_file_data))


#         # GET coa_id in Banking and Pass the bank_id Transaction Table and Main Details Table
#         bank=exp_data["coa_id"]
#         From_Bank=Banking.objects.get(coa_id=bank)

#         if(ExpRefundModelViewSets.ValidateDefaults(exp_data)==False):
#             print(" Ooops!!! Error Occured ",ExpRefundModelViewSets.logger)
            
#         print(exp_data)
#             #What if this ID is null , 
        	
#         branch_id=exp_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=exp_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)

#         vendor_id=exp_data["vendor_id"]
#         if vendor_id is not None:
#             vendor_id=Vendor.objects.get(vendor_id=vendor_id)
        
#         # Create Expense Refund
#         exped_id=ExpenseRefund.objects.create(
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         vendor_id=vendor_id,
#         is_expense_refund_generated=exp_data["is_expense_refund_generated"],
#         status=exp_data["status"],
#         from_account=exp_data["from_account"],
#         expense_type=exp_data["expense_type"],
#         gst_treatment=exp_data["gst_treatment"],
#         source_place=exp_data["source_place"],
#         destination_place=exp_data["destination_place"],
#         associated_expense=exp_data["associated_expense"],
#         hsn_code=exp_data["hsn_code"],
#         expense_refund_date=exp_data["expense_refund_date"],
#         sac=exp_data["sac"],
#         amount=exp_data["amount"],
#         attach_file=exp_file_data,
#         expense_refund_ref_no=exp_data["expense_refund_ref_no"],
#         description=exp_data["description"],
#         tax_rate=exp_data["tax_rate"],
#         tax_name=exp_data["tax_name"],
#         tax_type=exp_data["tax_type"],
#         tax_amount=exp_data["tax_amount"],
#         expense_total=exp_data["expense_total"],
#         received_via=exp_data["received_via"])
#         exped_id.save()
#         if exp_file_data is not None:
#             file_ext = os.path.splitext(exp_file_data.name)[1]
#             new_file_path = f'media/EXPR_{exped_id.exp_id}{file_ext}' 
#             with open(new_file_path, 'wb+') as destination:
#                 for chunk in exp_file_data.chunks():
#                     destination.write(chunk)
#             pth = os.path.join(Path(__file__).parent.parent, new_file_path)
#             print('file is here',pth)
#             exped_id.attach_file=pth
#             exped_id.save()

#         print("ExpRefund Created",exped_id,type(exped_id))

#          #2 Financial Transaction Prerequisites 
#         ## Credit Transaction 
#         ## SHould be added the amount TO_COA_ID 
#         # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA

        
#         FROM_COA=COA.objects.get(coa_id=exp_data["from_account"])


        
# #Commenting  By Shubham
# #region This a transaction without Master Transaction
# # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Database

#         expcredittrans=ExpRefundTransaction.objects.create(
#         exp_id=exped_id,
#         coa_id= FROM_COA,
#         company_id=company_id,
#         branch_id=branch_id,
#         vendor_id=vendor_id,
#         bank_id=From_Bank,
#         credit=exp_data["amount"],
#         status=exp_data["status"],
#         date=exp_data["expense_refund_date"],
#         transaction_module=exp_data["transaction_module"],
#         transaction_type=exp_data["transaction_type"]) 
#         expcredittrans.save()

        
#         print("Expense Refund_data2",expcredittrans,type(expcredittrans))



#         #Expense Refund dedit transaction
#         #as this is the  dedit entry hence the type is amount
#         TO_COA= COA.objects.get(coa_id=exp_data["coa_id"] )
#         expdebittrans=ExpRefundTransaction.objects.create(
#         exp_id=exped_id,
#         coa_id= TO_COA,
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         vendor_id=vendor_id,
#         debit=exp_data["amount"],
#         status=exp_data["status"],
#         date=exp_data["expense_refund_date"],
#         transaction_module=exp_data["transaction_module"],
#         transaction_type=exp_data["transaction_type"]) 
#         expdebittrans.save()
#         print("ExpensesRef_data3",expdebittrans,type(expdebittrans))

# #endregion

# #region Master Transaction Section
#         TO_COA =COA.objects.get(coa_id=exp_data["from_account"])
#         expmast=MasterTransaction.objects.create(
#         L1detail_id=exped_id.exp_id,
#         L1detailstbl_name='RefundMaster',
#         L2detail_id=From_Bank.bank_id,
#         L2detailstbl_name='BANK',
#         main_module='Banking',
#         module='MonenyIN',
#         sub_module='ExpenseRefund',
#         transc_deatils='Expense Refund',
#         banking_module_type=exp_data["transaction_module"],
#         journal_module_type=exp_data["transaction_module"],
#         trans_date=exp_data["expense_refund_date"],
#         trans_status=exp_data["status"],
#         debit=exp_data["amount"],
#         to_account=From_Bank.coa_id.coa_id,
#         to_acc_type=From_Bank.coa_id.account_type,
#         to_acc_head=From_Bank.coa_id.account_head,
#         to_acc_subhead=From_Bank.coa_id.account_subhead,
#         to_acc_name=From_Bank.coa_id.account_name,
#         credit=exp_data['amount'],
#         from_account=TO_COA.coa_id,
#         from_acc_type=TO_COA.account_type,
#         from_acc_head=TO_COA.account_head,
#         from_acc_subhead=TO_COA.account_subhead,
#         from_acc_name=TO_COA.account_name,
#         company_id=company_id,
#         vendor_id=vendor_id,
#         branch_id=branch_id)
#         expmast.save()
# #endregion
# #End Master Transaction     
#         serializer = ExpenseRefundSerializer(exped_id)
#         return Response(serializer.data)



# #Get coa id by ExpenseRefund

# @api_view(['GET'])
# def getexpenserefundbankbycoaid(request,pk):
#    queryset = COA.objects.get(pk=pk)
#    serializer=COAExpenseRefundSerializer(queryset)
#    return Response(serializer.data)




# ###########################################################################


# #InterstIncome

# class InterestIncomeModelViewSets(viewsets.ModelViewSet):
#     queryset=InterestIncome.objects.all()
#     serializer_class=InterestIncomeSerialiser
#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction
#     def ValidateDefaults(obj):
#         InterestIncomeModelViewSets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
#         retValue=True
#         if branch_id is None:
#             InterestIncomeModelViewSets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             InterestIncomeModelViewSets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             InterestIncomeModelViewSets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False 
#         return retValue

#     def create(self, request, *args, **kwargs):
#         intrestincome_data_converte= request.data['data']

#         print("#################################################")
#         print(intrestincome_data_converte)
#         print("Intrest Income Format is ",type(intrestincome_data_converte))
#         print("#################################################")
#         interestincome_data = json.loads(intrestincome_data_converte)
#         print("Converted Format is",type(interestincome_data))

#         intrestincome_file_data=request.FILES.get('attach_file')
#         print("IntrestIncome_data",type(intrestincome_file_data))

#         # GET coa_id in Banking and Pass the bank_id Transaction Table and Main Details Table
#         bank=interestincome_data["coa_id"]
#         From_Bank=Banking.objects.get(coa_id=bank)

#         if(InterestIncomeModelViewSets.ValidateDefaults(interestincome_data)==False):
#             print(" Ooops!!! Error Occured ",InterestIncomeModelViewSets.logger)
            
#         print(interestincome_data)
#             #What if this ID is null , 
        	
#         branch_id=interestincome_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=interestincome_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)
        
        
#         # create Interest income

#         iiad_id=InterestIncome.objects.create(
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         attach_file=intrestincome_file_data,
#         status=interestincome_data["status"],
#         interest_income_date=interestincome_data["interest_income_date"],
#         interest_income_ref_no=interestincome_data["interest_income_ref_no"],
#         description=interestincome_data["description"],
#         received_via=interestincome_data["received_via"],
#         amount=interestincome_data["amount"],
#         from_account=COA.objects.get(coa_id=interestincome_data["coa_id"]))
#         iiad_id.save()
#         if intrestincome_file_data is not None:

#             file_ext = os.path.splitext(intrestincome_file_data.name)[1]
#             new_file_path = f'INTREST/Intrest_{iiad_id.ii_id}{file_ext}' 
#             with open(new_file_path, 'wb+') as destination:
#                 for chunk in intrestincome_file_data.chunks():
#                     destination.write(chunk)
#             pth = os.path.join(Path(__file__).parent.parent, new_file_path)
#             print('file is here',pth)
#             iiad_id.attach_file=pth
#             iiad_id.save()
#             print("income_interest_created",iiad_id,type(iiad_id))
        
#          #2 Financial Transaction Prerequisites 
#         ## Credit Transaction 
#         ## SHould be added the amount TO_COA_ID 
#         # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA

# #Commenting By Shubham
# #region This a transaction without Master Transaction
# # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Databas

#         FROM_COA =COA.objects.get(company_id=company_id,account_name="Interest Income")
#         print(type(FROM_COA))
#         IICreditTransaction=InterestIncomeTransaction.objects.create(
#         ii_id=iiad_id,
#         coa_id=FROM_COA,
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         transaction_module=interestincome_data["transaction_module"],
#         status=interestincome_data["status"],
#         date=interestincome_data["interest_income_date"],
#         transaction_type=interestincome_data["transaction_type"],
#         credit=interestincome_data["amount"],)
#         IICreditTransaction.save()
#         print("interest_income_items",IICreditTransaction,type(IICreditTransaction)) 

#         TO_COA=COA.objects.get(coa_id=interestincome_data["coa_id"])
       
#         # Interst Incom Debit Transaction
#         IIdebitTransaction=InterestIncomeTransaction.objects.create(
#         ii_id=iiad_id,
#         coa_id=TO_COA,
#         company_id=company_id,
#         bank_id=From_Bank,
#         debit=interestincome_data["amount"],
#         transaction_module=interestincome_data["transaction_module"],
#         status=interestincome_data["status"],
#         date=interestincome_data["interest_income_date"],
#         transaction_type=interestincome_data["transaction_type"],
#         branch_id=branch_id)
#         IIdebitTransaction.save()
#         print("interest_income_items",IIdebitTransaction,type(IIdebitTransaction))
# #endregion 
# #region Master Transaction Section

#         TO_COA =COA.objects.get(company_id=company_id,account_name="Interest Income")
#         iimast=MasterTransaction.objects.create(
#         L1detail_id=iiad_id.ii_id,
#         L1detailstbl_name='IntrestIncome',
#         L2detail_id=From_Bank.bank_id,
#         L2detailstbl_name='BANK',
#         main_module='Banking',
#         module='MonenyIN',
#         sub_module='IntrestIncome',
#         transc_deatils='Intrest Income',
#         banking_module_type=interestincome_data["transaction_module"],
#         journal_module_type=interestincome_data["transaction_module"],
#         trans_date=interestincome_data["interest_income_date"],
#         trans_status=interestincome_data["status"],
#         debit=interestincome_data["amount"],
#         to_account=From_Bank.coa_id.coa_id,
#         to_acc_type=From_Bank.coa_id.account_type,
#         to_acc_head=From_Bank.coa_id.account_head,
#         to_acc_subhead=From_Bank.coa_id.account_subhead,
#         to_acc_name=From_Bank.coa_id.account_name,
#         credit=interestincome_data['amount'],
#         from_account=TO_COA.coa_id,
#         from_acc_type=TO_COA.account_type,
#         from_acc_head=TO_COA.account_head,
#         from_acc_subhead=TO_COA.account_subhead,
#         from_acc_name=TO_COA.account_name,
#         company_id=company_id,
#         branch_id=branch_id)
#         iimast.save() 
# #endregion
# # End Master Transaction Section     
        
#         serializer =InterestIncomeSerialiser(iiad_id)        
#         return Response(serializer.data)
		

     
# #InterestIncome by coaid

# @api_view(['GET'])
# def getinterestincomebankbycoaid(request,pk):
#    queryset = COA.objects.get(pk=pk)
#    serializer=COAforInterestIncomeSerializer(queryset)
#    return Response(serializer.data)


# #################################################################
     
# # Owners Contribution
# class OwnersContributionModelViewSets(viewsets.ModelViewSet):
#     queryset=OwnersContribution.objects.all()
#     serializer_class=OwnersContributionSerializer
#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction
#     def ValidateDefaults(obj):
#         OwnersContributionModelViewSets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
#         retValue=True
#         if branch_id is None:
#             OwnersContributionModelViewSets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             OwnersContributionModelViewSets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             OwnersContributionModelViewSets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False      
#         return retValue

#     def create(self, request, *args, **kwargs):
#         #ownerscontribution_data = request.data
#         oc_data_converte= request.data['data']
#         print(oc_data_converte)
#         print("OwnersContributionData Format is ",type(oc_data_converte))
#         # OC Convert Str to Dict Code
#         ownerscontribution_data = json.loads(oc_data_converte)
#         print("Converted Format is",type(ownerscontribution_data))

#         oc_file_data=request.FILES.get('attach_file')
#         print("ownerscontribution_data",type(oc_file_data))


#         # GET coa_id in Banking and Pass the bank_id Transaction Table and Main Details Table
#         bank=ownerscontribution_data["coa_id"]
#         From_Bank=Banking.objects.get(coa_id=bank)

#         if(InterestIncomeModelViewSets.ValidateDefaults(ownerscontribution_data)==False):
#             print(" Ooops!!! Error Occured ",InterestIncomeModelViewSets.logger)
            
#         print(ownerscontribution_data)
#             #What if this ID is null , 
        	
#         branch_id=ownerscontribution_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=ownerscontribution_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)

       

#         # Create OwnersContribution

#         ococ_id=OwnersContribution.objects.create(
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         transaction_module=ownerscontribution_data["transaction_module"],
#         status=ownerscontribution_data["status"],
#         transaction_type=ownerscontribution_data["transaction_type"],
#         from_account=ownerscontribution_data["from_account"],
#         owners_cont_date=ownerscontribution_data["owners_cont_date"],
#         owners_cont_ref_no=ownerscontribution_data["owners_cont_ref_no"],
#         amount=ownerscontribution_data["amount"],
#         attach_file=oc_file_data,
#         description=ownerscontribution_data["description"])
#         ococ_id.save()
#         if oc_file_data is not None:
#             file_ext = os.path.splitext(oc_file_data.name)[1]
#             new_file_path = f'media/OwnersContribution_{ococ_id.oc_id}{file_ext}' 
#             with open(new_file_path, 'wb+') as destination:
#                 for chunk in oc_file_data.chunks():
#                     destination.write(chunk)
#             pth = os.path.join(Path(__file__).parent.parent, new_file_path)
#             print('file is here',pth)
#             ococ_id.attach_file=pth
#             ococ_id.save()


#         print("OwnersContribution",ococ_id,type(ococ_id))

#         #2 Financial Transaction Prerequisites 
#         ## Credit Transaction 
#         ## SHould be added the amount TO_COA_ID 
#         # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA



# #Commenting By Shubham
# #region This a transaction without Master Transaction
# # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Databas
#         FORM_COA =COA.objects.get(coa_id=ownerscontribution_data["from_account"])
#         occredittransaction=OwnersContributionTransaction.objects.create(
#         oc_id=ococ_id,
#         bank_id=From_Bank,
#         coa_id=FORM_COA,
#         company_id=company_id,
#         branch_id=branch_id,
#         transaction_module=ownerscontribution_data["transaction_module"],
#         status=ownerscontribution_data["status"],
#         date=ownerscontribution_data["owners_cont_date"],
#         transaction_type=ownerscontribution_data["transaction_type"],
#         credit=ownerscontribution_data["amount"],) 
#         occredittransaction.save()  
#         print("ownerscontribution",occredittransaction,type(occredittransaction))


#         #Debit Transaction OwnersContribution
#         TO_COA =COA.objects.get(coa_id=ownerscontribution_data["coa_id"])
#         ocdebittransaction=OwnersContributionTransaction.objects.create(
#         oc_id=ococ_id,
#         coa_id=TO_COA,
#         bank_id=From_Bank,
#         company_id=company_id,
#         branch_id=branch_id,
#         transaction_module=ownerscontribution_data["transaction_module"],
#         status=ownerscontribution_data["status"],
#         date=ownerscontribution_data["owners_cont_date"],
#         transaction_type=ownerscontribution_data["transaction_type"],
#         debit=ownerscontribution_data["amount"],) 
#         ocdebittransaction.save()  
#         print("ownerscontribution",ocdebittransaction,type(ocdebittransaction))
# #endregion 

# #region Master Transaction Section

#         TO_COA =COA.objects.get(coa_id=ownerscontribution_data["from_account"])
#         print('""""""""""""',TO_COA)  
#         ocmast=MasterTransaction.objects.create(
#         L1detail_id=ococ_id.oc_id,
#         L1detailstbl_name='OwnerContribution',
#         L2detail_id=From_Bank.bank_id,
#         L2detailstbl_name='BANK',
#         main_module='Banking',
#         module='MonenyIN',
#         sub_module='OwnerContribution',
#         transc_deatils='Owner Contribution',
#         banking_module_type=ownerscontribution_data["transaction_module"],
#         journal_module_type=ownerscontribution_data["transaction_module"],
#         trans_date=ownerscontribution_data["owners_cont_date"],
#         trans_status=ownerscontribution_data["status"],
#         debit=ownerscontribution_data["amount"],
#         to_account=From_Bank.coa_id.coa_id,
#         to_acc_type=From_Bank.coa_id.account_type,
#         to_acc_head=From_Bank.coa_id.account_head,
#         to_acc_subhead=From_Bank.coa_id.account_subhead,
#         to_acc_name=From_Bank.coa_id.account_name,
#         credit=ownerscontribution_data['amount'],
#         from_account=TO_COA.coa_id,
#         from_acc_type=TO_COA.account_type,
#         from_acc_head=TO_COA.account_head,
#         from_acc_subhead=TO_COA.account_subhead,
#         from_acc_name=TO_COA.account_name,
#         company_id=company_id,
#         branch_id=branch_id)
#         ocmast.save()      
       
# #endregion 

# #End Master Transaction Section

#         serializer=OwnersContributionSerializer(ococ_id)      
#         return Response(serializer.data)

# # Owners Contribution by coaid

# @api_view(['GET'])
# def getownerscontributionbankbycoaid(request,pk):
#    queryset = COA.objects.get(pk=pk)
#    serializer=COAOCSerializer(queryset)
#    return Response(serializer.data)

# #################################################################
# # Debit Note Refund lable is Vendor Credit Refund
# #Vendor Credit Refund
# # Debit Note Refund
# class DebitNoteRefundModelViewSets(viewsets.ModelViewSet):
#     queryset=RefundMaster.objects.all()
#     serializer_class=Refund_Serializer

#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction
#     def ValidateDefaults(obj):
#         DebitNoteRefundModelViewSets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
#         vendor_id=obj["vendor_id"]
#         retValue=True
#         if vendor_id is None:
#             DebitNoteRefundModelViewSets.logger.append("Vendor  iD is Null Please Provide a Vendor ID")
#             retValue= False  
#         if branch_id is None:
#             DebitNoteRefundModelViewSets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             DebitNoteRefundModelViewSets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             DebitNoteRefundModelViewSets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False      
#         return retValue

#     def create(self, request, *args, **kwargs):
#         debitnote_data = request.data

#         # GET coa_id in Banking and Pass the bank_id Transaction Table and Main Details Table
#         bank=debitnote_data["coa_id"]
#         From_Bank=Banking.objects.get(coa_id=bank)

#         if(DebitNoteRefundModelViewSets.ValidateDefaults(debitnote_data)==False):
#             print(" Ooops!!! Error Occured ",DebitNoteRefundModelViewSets.logger)
            
#         print(debitnote_data)
#             #What if this ID is null , 
        	
#         branch_id=debitnote_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=debitnote_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)

#         vendor_id=debitnote_data["vendor_id"]
#         if vendor_id is not None:
#             vendor_id=Vendor.objects.get(vendor_id=vendor_id)
            
#         # company_year_id=debitnote_data..get("company_year_id")
#         # if company_year_id is not None:
#         #     company_year_id=Company_Year.objects.get(company_year_id=company_year_id)


#         debitnote_id=debitnote_data["dn_id"]
#         print("debit note id is ",debitnote_id,type(debitnote_id))

#         is_bank_transaction="True"
#         if is_bank_transaction == "True":
            
#         # Create DebitNoteRefund

#             debit_id=RefundMaster.objects.create(
#             company_id=company_id,
#             branch_id=branch_id,
#             bank_id=From_Bank,
#             vendor_id=vendor_id,
#             refrence_id=debitnote_id,
#             is_bank_transaction=True,
#             coa_id=COA.objects.get(coa_id=debitnote_data["coa_id"]),
#             is_dn_refund_generated=debitnote_data["is_dn_refund_generated"],
#             refund_date=debitnote_data["refund_on"],
#             status=debitnote_data["status"],
#             refund_balance_amount=debitnote_data["refund_balance_amount"],
#             refund_ref_no=debitnote_data["refund_ref_no"],
#             amount=debitnote_data["amount"],
#             payment_mode=debitnote_data["payment_mode"],
#             serial_ref=debitnote_data["dn_serial"],
#             amount_ref=debitnote_data["dn_amount"],
#             description=debitnote_data["description"])
#             debit_id.save()
#             print("Debit Note Refund",debit_id,type(debit_id))




            
#             #2 Financial Transaction Prerequisites 
#             ## Credit Transaction 
#             ## SHould be added the amount TO_COA_ID 
#             # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA

        
#             # Get The COA Table  Account Name is Account Payables and Pass The coa_id in Debit Note Refund Transaction Table 

            
#     #Commenting By Shubham
#     #region This a transaction without Master Transaction
#     # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Databas


#             FROM_COA =COA.objects.get(company_id=company_id,account_name="Account Payables") 
#             print(type(FROM_COA))    
#             dnrefundcredittransaction=DebitNoteRefundTransaction.objects.create(
#             rm_id=debit_id,
#             coa_id=FROM_COA,
#             vendor_id=vendor_id,
#             company_id=company_id,
#             branch_id=branch_id,
#             bank_id=From_Bank,
#             transaction_module=debitnote_data["transaction_module"],
#             status=debitnote_data["status"],
#             date=debitnote_data["refund_on"],
#             transaction_type=debitnote_data["transaction_type"],
#             credit=debitnote_data["amount"],) 
#             dnrefundcredittransaction.save()  
#             print("debitnoterefund",dnrefundcredittransaction,type(dnrefundcredittransaction))

#             #DebitNoteRefund Debit Transaction

#             TO_COA =COA.objects.get(coa_id=debitnote_data["coa_id"])
#             dnrefunddebittransaction=DebitNoteRefundTransaction.objects.create(
#             rm_id=debit_id,
#             coa_id=TO_COA,
#             bank_id=From_Bank,
#             company_id=company_id,
#             branch_id=branch_id,
#             vendor_id=vendor_id,
#             transaction_module=debitnote_data["transaction_module"],
#             status=debitnote_data["status"],
#             date=debitnote_data["refund_on"],
#             transaction_type=debitnote_data["transaction_type"],
#             debit=debitnote_data["amount"],) 
#             dnrefunddebittransaction.save()  
#             print("DebitNoteRefund",dnrefunddebittransaction,type(dnrefunddebittransaction))
#     #endregion 

#     #region  Master Transaction Section

#             TO_COA = COA.objects.get(company_id=company_id,account_name="Account Payables")
#             print('""""""""""""',TO_COA)  
#             dnrmast=MasterTransaction.objects.create(
#             L1detail_id=debit_id.rm_id,
#             L1detailstbl_name='RefundMaster',
#             L2detail_id=From_Bank.bank_id,
#             L2detailstbl_name='BANK',
#             L3detail_id=debitnote_id,
#             L3detailstbl_name='Debit Note',
#             main_module='Banking',
#             module='MonenyIN',
#             sub_module='DebitNote Refund',
#             transc_deatils='Debit Note Refund',
#             banking_module_type=debitnote_data["transaction_module"],
#             journal_module_type=debitnote_data["transaction_module"],
#             trans_date=debitnote_data["refund_on"],
#             trans_status=debitnote_data["status"],
#             debit=debitnote_data["amount"],
#             to_account=From_Bank.coa_id.coa_id,
#             to_acc_type=From_Bank.coa_id.account_type,
#             to_acc_head=From_Bank.coa_id.account_head,
#             to_acc_subhead=From_Bank.coa_id.account_subhead,
#             to_acc_name=From_Bank.coa_id.account_name,
#             credit=debitnote_data['amount'],
#             from_account=TO_COA.coa_id,
#             from_acc_type=TO_COA.account_type,
#             from_acc_head=TO_COA.account_head,
#             from_acc_subhead=TO_COA.account_subhead,
#             from_acc_name=TO_COA.account_name,
#             company_id=company_id,
#             vendor_id=vendor_id,
#             branch_id=branch_id)
#             dnrmast.save() 
            
#     #endregion 
#     #End MasterTransaction Section
#             dn_id=debitnote_data["dn_id"]
#             if dn_id is not None:
#                 dn_id=DebitNote.objects.get(dn_id=dn_id)

#                 balance_amount=debitnote_data["refund_balance_amount"]
#                 print("Amount values are",balance_amount,type(balance_amount))
#                 if balance_amount == 0:
#                     print('dn_id', dn_id)
#                     dn_id.balance_amount= debitnote_data["refund_balance_amount"]           
#                     dn_id.status='Closed'
#                     dn_id.save()
#                     print('Debit status updated to ', dn_id.status)
            
#                 elif balance_amount >= 0:
#                     print('debit note id of else', dn_id)
#                     dn_id.balance_amount= debitnote_data["refund_balance_amount"]            
#                     dn_id.save()       
#                     print('Debit note amount due updated to ', dn_id.balance_amount)
#                 else:
#                     print('dn_id', dn_id)              
#                     dn_id.status='open'
#                     dn_id.save()
#                     print('Debit note status updated to ', dn_id.status)
#             serializer =Refund_Serializer(debit_id)         
#             return Response(serializer.data)

# # get DebitNoteRefund by coaid
# @api_view(['GET'])
# def getdebitnoterefundbankbycoaid(request,pk):
#    queryset = COA.objects.get(pk=pk)
#    serializer=COADebitNoteRefundSerializer(queryset)
#    return Response(serializer.data)	  
	  
# #get DebitNote status open by vendor id	  


# @api_view(['GET'])
# def getdebitnotebyvendorid(request,pk):
#    queryset = Vendor.objects.get(pk=pk)
#    serializer=VendorDebitNoteRefSerializer(queryset)
#    return Response(serializer.data)	  	  
# ################################################################


# class ExpenseBankModelViewSets(viewsets.ModelViewSet):
#     queryset=ExpenseRecord.objects.all()
#     serializer_class=ExpbankSerializer 
#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction
#     def ValidateDefaults(obj):
#         ExpenseBankModelViewSets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
#         retValue=True
#         if branch_id is None:
#             ExpenseBankModelViewSets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             ExpenseBankModelViewSets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             ExpenseBankModelViewSets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False      
#         return retValue    
    

#     def create(self, request, *args, **kwargs):
#         expbank_data_converte= request.data['data']
#        # expbank_data = request.data
#         expbank_data = json.loads(expbank_data_converte)
#         print("Converted Format is",type(expbank_data))
#         try:
#             expbank_file_data=request.FILES.get('attach_file')
#         except KeyError:
#             return response("file not uploaded")
#         print("expbank_data",type(expbank_file_data))

#         print('""""""""""""',expbank_data)

#         # GET coa_id in Banking and Pass the bank_id Transaction Table and Main Details Table
#         bank=expbank_data["paid_through"]
#         From_Bank=Banking.objects.get(coa_id=bank)

#         if(ExpenseBankModelViewSets.ValidateDefaults(expbank_data)==False):
#             print(" Ooops!!! Error Occured ",ExpenseBankModelViewSets.logger)
            
#         print(expbank_data)
           
#             #What if this ID is null , 
#         # Branch Id Null	
#         branch_id=expbank_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         #Company ID Null
#         company_id=expbank_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)

#         #Vendor ID Null
#         vendor_id=expbank_data["vendor_id"]
#         if vendor_id is not None:
#             vendor_id=Vendor.objects.get(vendor_id=vendor_id)

#         #Customer Id Null    
#         customer_id=expbank_data["customer_id"]
#         if customer_id is not None:
#             customer_id=SalesCustomer.objects.get(customer_id=customer_id)
            
#         company_year_id=expbank_data.get("company_year_id")
#         if company_year_id is not None:
#             company_year_id=Company_Year.objects.get(company_year_id=company_year_id)

#         # Create ExpenseBank

#         expensebank_id=ExpenseRecord.objects.create(
#         company_id=company_id,
#         customer_id=customer_id,
#         bank_id=From_Bank,
#         vendor_id=vendor_id,
#         is_expense_generated=expbank_data["is_expense_generated"],
#         paid_through=expbank_data["paid_through"],
#         status=expbank_data["status"],
#         expense_date=expbank_data["expense_date"],
#         expense_serial=expbank_data["expense_serial"],        
#         expense_status=expbank_data["expense_status"],
#         expense_type=expbank_data["expense_type"],
#         hsn_code=expbank_data["hsn_code"],
#         sac=expbank_data["sac"],
#         invoice_serial=expbank_data["invoice_serial"],
#         amount=expbank_data["amount"],
#         notes=expbank_data["notes"],
#         tax_rate=expbank_data["tax_rate"],
#         tax_name=expbank_data["tax_name"],
#        # tax_type=expbank_data["tax_type"],
#        # tax_amount=expbank_data["tax_amount"],
#        # reverse_charge=expbank_data["reverse_charge"],
#         expense_total=expbank_data["expense_total"],
#         attach_file=expbank_file_data)
#         expensebank_id.save()
#         if expbank_file_data is not None:
#             file_ext = os.path.splitext(expbank_file_data.name)[1]
#             new_file_path = f'media/Exp_{expensebank_id.er_id}{file_ext}' 
#             with open(new_file_path, 'wb+') as destination:
#                 for chunk in expbank_file_data.chunks():
#                     destination.write(chunk)
#             pth = os.path.join(Path(__file__).parent.parent, new_file_path)
#             print('file is here',pth)
#             expensebank_id.attach_file=pth
#             expensebank_id.save()

#         print("ExpenseBank",expensebank_id,type(expensebank_id))


#         #2 Financial Transaction Prerequisites 
#         ## Credit Transaction 
#         ## SHould be added the amount TO_COA_ID 
#         # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA
        
#         FROM_COA =COA.objects.get(coa_id=expbank_data["coa_id"])

        
# #Commenting By Shubham
# #region This a transaction without Master Transaction
# # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Database
#         expensebankcredittransaction=ExpenseBankTransaction.objects.create(
#         expbank_id=expensebank_id,
#         coa_id=FROM_COA,
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         transaction_module=expbank_data["transaction_module"],
#         transaction_type=expbank_data["transaction_type"],
#         date=expbank_data["expense_date"],
#         status=expbank_data["status"],
#         credit=expbank_data["amount"],) 
#         expensebankcredittransaction.save()  
#         print("expense bank transaction",expensebankcredittransaction,type(expensebankcredittransaction))

#         # Debit Transction Expensebank

#         TO_COA =COA.objects.get(coa_id=expbank_data["paid_through"])
#         expensebankdebitransaction=ExpenseBankTransaction.objects.create(
#         expbank_id=expensebank_id,
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         coa_id=TO_COA,
#         transaction_module=expbank_data["transaction_module"],
#         transaction_type=expbank_data["transaction_type"],
#         date=expbank_data["expense_date"],
#         status=expbank_data["status"],
#         credit=expbank_data["amount"],) 
#         expensebankdebitransaction.save()  
#         print("expense bank transaction",expensebankdebitransaction,type(expensebankdebitransaction))
# #endregion
# #region Master Transaction Section 
#         TO_COA = COA.objects.get(coa_id=expbank_data["coa_id"])
#         print('""""""""""""',TO_COA)  
#         expmast=MasterTransaction.objects.create(
#         L1detail_id=expensebank_id.er_id,
#         L1detailstbl_name='ExpenseRecord',
#         L2detail_id=From_Bank.bank_id,
#         L2detailstbl_name='BANK',
#         main_module='Banking',
#         module='MonenyOut',
#         sub_module='ExpenseBank',
#         transc_deatils='Expense Bank',
#         banking_module_type=expbank_data["transaction_module"],
#         journal_module_type=expbank_data["transaction_module"],
#         trans_date=expbank_data["expense_date"],
#         trans_status=expbank_data["status"],
#         debit=expbank_data["amount"],
#         to_account=TO_COA.coa_id,
#         to_acc_type=TO_COA.account_type,
#         to_acc_head=TO_COA.account_head,
#         to_acc_subhead=TO_COA.account_subhead,
#         to_acc_name=TO_COA.account_name,
#         credit=expbank_data['amount'],
#         from_account=From_Bank.coa_id.coa_id,        
#         from_acc_type=From_Bank.coa_id.account_type,
#         from_acc_head=From_Bank.coa_id.account_head,
#         from_acc_subhead=From_Bank.coa_id.account_subhead,
#         from_acc_name=From_Bank.coa_id.account_name,
#         company_id=company_id,
#         customer_id=customer_id,
#         vendor_id=vendor_id,
#         branch_id=branch_id)
#         expmast.save() 
# #endregion
# #End Of Master Transaction Section

#         serializer =ExpbankSerializer(expensebank_id)
#         print(serializer.data) 
#         return Response(serializer.data)
        

# # Expensebank by coaid
# @api_view(['GET'])
# def getexpensebankbycoaid(request,pk):
#    queryset = COA.objects.get(pk=pk)
#    serializer=COAExpBankSerializer(queryset)
#    return Response(serializer.data)

# ##############################################################
# # Transfer from Another Account

# class TFAAModelViewSets(viewsets.ModelViewSet):
#     queryset=TransferFromAnotherAccount.objects.all()
#     serializer_class=TFAASerializer

#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction
#     def ValidateDefaults(obj):
#         TFAAModelViewSets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
#         retValue=True
#         if branch_id is None:
#             TFAAModelViewSets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             TFAAModelViewSets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             TFAAModelViewSets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False      
#         return retValue    
    

#     def create(self, request, *args, **kwargs):
#         tfaa_data_converte= request.data['data']

#         print("#################################################")
#         print(tfaa_data_converte)
#         print("TFAA Data Format is ",type(tfaa_data_converte))
#         print("#################################################")
#         # PR Convert Str to Dict Code
#         tfaa_data = json.loads(tfaa_data_converte)
#         print("Converted Format is",type(tfaa_data))

#         tfaa_file_data=request.FILES.get('attach_file')
#         print("transafer from_data",type(tfaa_file_data))


#         # GET coa_id in Banking and Pass the bank_id Transaction Table and Main Details Table
#         bank=tfaa_data["coa_id"]
#         From_Bank=Banking.objects.get(coa_id=bank)


#         if(TFAAModelViewSets.ValidateDefaults(tfaa_data)==False):
#             print(" Ooops!!! Error Occured ",TFAAModelViewSets.logger)
            
#         print(tfaa_data)
#             #What if this ID is null , 
        	
#         branch_id=tfaa_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=tfaa_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)
            
#         company_year_id=tfaa_data.get("company_year_id")
#         if company_year_id is not None:
#             company_year_id=Company_Year.objects.get(company_year_id=company_year_id)

#         # create Transfer From Another account

#         tfaac_id=TransferFromAnotherAccount.objects.create(
#         company_id=company_id,
#         branch_id=branch_id, 
#         bank_id=From_Bank,
#         attach_file=tfaa_file_data,      
#         from_account=tfaa_data["from_account"],
#         amount=tfaa_data["amount"],
#         transfer_from_date=tfaa_data["transfer_from_date"],
#         transfer_from_ref_no=tfaa_data["transfer_from_ref_no"],
#         description=tfaa_data["description"],
#         status=tfaa_data["status"])
#         tfaac_id.save()
#         if tfaa_file_data is not None:
#             file_ext = os.path.splitext(tfaa_file_data.name)[1]
#             new_file_path = f'media/TTAA_{tfaac_id.tfaa_id}{file_ext}' 
#             with open(new_file_path, 'wb+') as destination:
#                 for chunk in tfaa_file_data.chunks():
#                     destination.write(chunk)
#             pth = os.path.join(Path(__file__).parent.parent, new_file_path)
#             print('file is here',pth)
#             tfaac_id.attach_file=pth
#             tfaac_id.save()
#             print("transfer to another account",tfaac_id,type(tfaac_id))


#          #2 Financial Transaction Prerequisites 
#         ## Credit Transaction 
#         ## SHould be added the amount TO_COA_ID 
#         # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA
        
# #Commenting By Shubham
# #region This a transaction without Master Transaction
# # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Database
        
#         FROM_COA =COA.objects.get(coa_id=tfaa_data["from_account"])
#         tfaacredittransaction=TransferFromAnotherAccountTransaction.objects.create(
#         tfaa_id=tfaac_id,
#         coa_id=FROM_COA,
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         transaction_module=tfaa_data["transaction_module"],
#         transaction_type=tfaa_data["transaction_type"],
#         date=tfaa_data["transfer_from_date"],
#         status=tfaa_data["status"],
#         credit=tfaa_data["amount"],) 
#         tfaacredittransaction.save()  
#         print("transfer from another account",tfaacredittransaction,type(tfaacredittransaction))


#         #Debit Transaction Transfer From Another Account 
#         TO_COA =COA.objects.get(coa_id=tfaa_data["coa_id"])
#         tfaadebittransaction=TransferFromAnotherAccountTransaction.objects.create(
#         tfaa_id=tfaac_id,
#         coa_id=TO_COA,
#         company_id=company_id,
#         branch_id=branch_id,
#         bank_id=From_Bank,
#         transaction_module=tfaa_data["transaction_module"],
#         transaction_type=tfaa_data["transaction_type"],
#         status=tfaa_data["status"],
#         date=tfaa_data["transfer_from_date"],
#         debit=tfaa_data["amount"],) 
#         tfaadebittransaction.save()  
#         print("transfer from another account",tfaadebittransaction,type(tfaadebittransaction))

# #endregion
# #region  Master Transaction Section

#         TO_COA =COA.objects.get(coa_id=tfaa_data["from_account"])
#         TFAAmast=MasterTransaction.objects.create(
#         L1detail_id=tfaac_id.tfaa_id,
#         L1detailstbl_name='TFAA',
#         L2detail_id=From_Bank.bank_id,
#         L2detailstbl_name='BANK',
#         main_module='Banking',
#         module='MonenyIN',
#         sub_module='TFAA',
#         transc_deatils='Transfer From Another Account',
#         banking_module_type=tfaa_data["transaction_module"],
#         journal_module_type=tfaa_data["transaction_module"],
#         trans_date=tfaa_data["transfer_from_date"],
#         trans_status=tfaa_data["status"],
#         debit=tfaa_data["amount"],
#         to_account=From_Bank.coa_id.coa_id,
#         to_acc_type=From_Bank.coa_id.account_type,
#         to_acc_head=From_Bank.coa_id.account_head,
#         to_acc_subhead=From_Bank.coa_id.account_subhead,
#         to_acc_name=From_Bank.coa_id.account_name,
#         credit=tfaa_data['amount'],
#         from_account=TO_COA.coa_id,
#         from_acc_type=TO_COA.account_type,
#         from_acc_head=TO_COA.account_head,
#         from_acc_subhead=TO_COA.account_subhead,
#         from_acc_name=TO_COA.account_name,
#         company_id=company_id,
#         branch_id=branch_id)
#         TFAAmast.save()      
        
# # endregion 
# #End Master Transaction Section
#         serializer =TFAASerializer(tfaac_id)    
#         return Response(serializer.data)


# # gettransferfromanotheraccountbycoaid

# @api_view(['GET'])
# def gettransferfromanotheraccountbycoaid(request,pk):
#    queryset = COA.objects.get(pk=pk)
#    serializer=COAforTFAA(queryset)
#    return Response(serializer.data)

# ###########################################################################
# #Vendor Advance Refund
# # VendorPaymentRefund View Sets
# class VendorPaymentRefModelViewSets(viewsets.ModelViewSet):
#     queryset=RefundMaster.objects.all()
#     serializer_class=Refund_Serializer
    
#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction
#     def ValidateDefaults(obj):
#         VendorPaymentRefModelViewSets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
#         vendor_id=obj["vendor_id"]
#         retValue=True
#         if vendor_id is None:
#             VendorPaymentRefModelViewSets.logger.append("Vendor iD is Null Please Provide a Vendor ID")
#             retValue= False     
#         if branch_id is None:
#             VendorPaymentRefModelViewSets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             VendorPaymentRefModelViewSets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             VendorPaymentRefModelViewSets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False      
#         return retValue    
    


#     def create(self, request, *args, **kwargs):
#         vpr_data = request.data

#         # GET coa_id in Banking and Pass the bank_id Transaction Table and Main Details Table
#         bank=vpr_data["coa_id"]
#         From_Bank=Banking.objects.get(coa_id=bank)

#         if(VendorPaymentRefModelViewSets.ValidateDefaults(vpr_data)==False):
#             print(" Ooops!!! Error Occured ",VendorPaymentRefModelViewSets.logger)
            
#         print(vpr_data)
#             #What if this ID is null , 
        	
#         branch_id=vpr_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=vpr_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)       


#         vendor_id=vpr_data["vendor_id"]
#         if vendor_id is not None:
#             vendor_id=Vendor.objects.get(vendor_id=vendor_id)

#         Vendoradvanced_id=vpr_data["va_id"]
#         print("vendor Advanced id is ",Vendoradvanced_id,type(Vendoradvanced_id))
        
#         is_bank_transaction="True"
#         if is_bank_transaction == "True":
            

#         # Create Vendor Payment Refund

#             vpred_id=RefundMaster.objects.create(
#             company_id=company_id,
#             branch_id=branch_id,
#             bank_id=From_Bank,
#             vendor_id=vendor_id,
#             is_bank_transaction=True,
#             refrence_id=vpr_data["va_id"],
#             status=vpr_data["status"],
#             coa_id=COA.objects.get(coa_id=vpr_data["coa_id"]),
#             is_vend_advance_refund_generated=vpr_data["is_vendor_payment_refund_generated"],
#             refund_date=vpr_data["vendor_payment_date"],
#             serial_ref_no=vpr_data["vendor_payment_ref_no"],
#             refund_balance_amount=vpr_data["amount_excess"],
#             payment_mode=vpr_data["received_via"],
#             amount=vpr_data["amount"],
#             serial_ref=vpr_data["payment_serial"],
#             description=vpr_data["description"])
#             vpred_id.save()
#             print("Created Vendor Payment",vpred_id,type(vpred_id))

            
#             #2 Financial Transaction Prerequisites 
#             ## Credit Transaction 
#             ## SHould be added the amount TO_COA_ID 
#             # Refer the Excel coa_id refers  Bank COA it depends on the Form whether it is To_COA or From_COA

#             # Get The COA Table  Account Name is Perpaid Expenses and Pass The coa_id in VendorPayment Refund Transaction Table 


    
#             FROM_COA =COA.objects.get(company_id=company_id,account_name='Account Payables') 
            
#     #Commenting By Shubham
#     #region This a transaction without Master Transaction
#     # This Region is the Credit And Debit Transaction the vlaues are Two rows Added in Database
#             vprcredittransaction=VendorPaymentRefTransaction.objects.create(
#             rm_id=vpred_id,
#             coa_id=FROM_COA,
#             company_id=company_id,
#             branch_id=branch_id,
#             bank_id=From_Bank,
#             vendor_id=vendor_id,
#             transaction_module=vpr_data["transaction_module"],
#             status=vpr_data["status"],
#             transaction_type=vpr_data["transaction_type"],
#             date=vpr_data["vendor_payment_date"],
#             credit=vpr_data["amount"]) 
#             vprcredittransaction.save()  
#             print("debitamount vendorpaymentrefund",vprcredittransaction,type(vprcredittransaction))

#             #Debit Transaction Vendor PaymentRefund

#             TO_COA =COA.objects.get(coa_id=vpr_data["coa_id"])
#             vprdebittransaction=VendorPaymentRefTransaction.objects.create(
#             rm_id=vpred_id,
#             company_id=company_id,
#             branch_id=branch_id,
#             coa_id=TO_COA,
#             bank_id=From_Bank,
#             vendor_id=vendor_id,
#             transaction_module=vpr_data["transaction_module"],
#             status=vpr_data["status"],
#             date=vpr_data["vendor_payment_date"],
#             transaction_type=vpr_data["transaction_type"],
#             debit=vpr_data["amount"],) 
#             vprdebittransaction.save()  
#             print("Vendorpaymentrefund",vprdebittransaction,type(vprdebittransaction))
#     #endregion 
#     #region Master Transaction Section

#             TO_COA =COA.objects.get(company_id=company_id,account_name='Account Payables')
#             vpcredittrans=MasterTransaction.objects.create(
#             L1detail_id=vpred_id.rm_id,
#             L1detailstbl_name='RefundMaster',
#             L2detail_id=From_Bank.bank_id,
#             L2detailstbl_name='BANK',
#             L3detail_id=Vendoradvanced_id,
#             L3detailstbl_name='Vendor Advanced',
#             main_module='Banking',
#             module='MonenyIN',
#             sub_module='Vendor Advanced Payment',
#             transc_deatils='Vendor Advanced Payment',
#             banking_module_type=vpr_data["transaction_module"],
#             journal_module_type=vpr_data["transaction_module"],
#             trans_date=vpr_data["vendor_payment_date"],
#             trans_status=vpr_data["status"],
#             debit=vpr_data["amount"],
#             to_account=From_Bank.coa_id.coa_id,
#             to_acc_type=From_Bank.coa_id.account_type,
#             to_acc_head=From_Bank.coa_id.account_head,
#             to_acc_subhead=From_Bank.coa_id.account_subhead,
#             to_acc_name=From_Bank.coa_id.account_name,
#             credit=vpr_data['amount'],
#             from_account=TO_COA.coa_id,
#             from_acc_type=TO_COA.account_type,
#             from_acc_head=TO_COA.account_head,
#             from_acc_subhead=TO_COA.account_subhead,
#             from_acc_name=TO_COA.account_name,
#             company_id=company_id,
#             vendor_id=vendor_id,
#             branch_id=branch_id)
#             vpcredittrans.save()      
        
#     #endregion 
#     #End Master Transaction Section

#             va_id=vpr_data["va_id"]
#             if va_id is not None:
#                 va_id=VendorAdvanced.objects.get(va_id=va_id)

#                 balance_amount=vpr_data["amount_excess"]
                
#                 print("Amount values are",balance_amount,type(balance_amount))
#                 if balance_amount >= 0:
#                     print('Vendor Advanced id of else', va_id)
#                     va_id.balance_amount= vpr_data["amount_excess"]            
#                     va_id.save()       
#                     print('Vendor Advanced Amount updated to ', va_id.balance_amount)
#                 else:     
#                     print('cn_id', va_id)              
#                     print('Vendor Advanced status is Not updated ')
                

#             serializer =Refund_Serializer(vpred_id)         
#             return Response(serializer.data)	   


# # get VendorPaymentRefund by coaid
# @api_view(['GET'])
# def getvendorpaymentrefundbankbycoaid(request,pk):
#    queryset = COA.objects.get(pk=pk)
#    serializer=COAVendorPaymentRefundSerializer(queryset)
#    return Response(serializer.data)	  


# @api_view(['GET'])
# def getexcessamountpaymentbyvendorid(request,pk):
#    queryset = Vendor.objects.get(pk=pk)
#    serializer=VendorExAmountSerializer(queryset)
#    return Response(serializer.data)

# @api_view(['GET'])
# def getvendorpaymentrefbyvendorid(request,pk):
#    queryset = Vendor.objects.get(pk=pk)
#    serializer=VendorpaymenttrefSerializer(queryset)
#    return Response(serializer.data)	  

# ##VendorPaymentRefund Nested Serializer
# class VPRbyVidSerializer(serializers.ModelSerializer):
#    vid_excessamount=Refund_Serializer(many=True, read_only=True)
#    class Meta:
#       model=Vendor
#       fields= ('vendor_id', 'vid_excessamount')
	  
# ######################################################################
# #Vendor Payment
# class VendorPaymentModelViewSets(viewsets.ModelViewSet):
#     queryset=VendorPayment.objects.all()
#     serializer_class=VendorPaymentSerializer

#     logger=[]
#     # Forone API are going to make three append append namely for Two Main Sections
#       #  1: Table Details:Details of the Table which stores the Descriotion and the metadata
#       #  2: Financial Transaction: 
#         #2.1 Credit Transation
#         #2.2 Debit Transaaction
#     def ValidateDefaults(obj):
#         VendorPaymentModelViewSets.logger=[]
#         ## Validation Section
#         branch_id=obj["branch_id"]
#         company_id=obj["company_id"]
#         retValue=True
#         if branch_id is None:
#             VendorPaymentModelViewSets.logger.append("Branch iD is Null Please Provide a Branch ID")
#             retValue= False        
#         if(company_id is  None ):
#             VendorPaymentModelViewSets.logger.append("company ID is Null Please Provide a company ID")
#             retValue= False            
#         if(type(company_id!=uuid)):
#             VendorPaymentModelViewSets.logger.append("company ID is not a Valid UUID Please Provide a valid company ID ")
#             retValue= False      
#         return retValue  

#     def create(self, request, *args, **kwargs):
#         vp_data = request.data

#         # GET coa_id in Banking and Pass the bank_id Transaction Table and Main Details Table
#         bank=vp_data["paid_through"]
#         print("bank", bank)
#         From_Bank=Banking.objects.get(coa_id=bank)

#         if(VendorPaymentModelViewSets.ValidateDefaults(vp_data)==False):
#             print(" Ooops!!! Error Occured ",VendorPaymentModelViewSets.logger)
            
#         print(vp_data)
            
#             #What if this ID is null , 
        	
#         branch_id=vp_data["branch_id"]
#         if branch_id is not None:
#             branch_id=Branch.objects.get(branch_id=branch_id)

#         company_id=vp_data["company_id"]
#         if company_id is not None:
#             company_id=Company.objects.get(company_id=company_id)
        
        
#         company_year_id=vp_data.get("company_year_id")
#         if company_year_id is not None:
#             company_year_id=Company_Year.objects.get(company_year_id=company_year_id)
        
#         bill_id=Bill.objects.get(bill_id=vp_data["bill_id"])
#         # Create DebitNoteRefund
#         # transaction_module=vp_data["transaction_module"]
#         # print("transaction module", transaction_module)
#         is_bank_transaction="True"

#         if is_bank_transaction=="True":                        

#             vped_id=PaymentMade.objects.create(
#             company_id=company_id,
#             branch_id=branch_id,
#             bank_id=From_Bank,
#             vendor_id=Vendor.objects.get(vendor_id=vp_data["vendor_id"]),
#             paid_through=vp_data["paid_through"],
#             status=vp_data["status"],
#             is_bank_transaction=True,
#             payment_ref_no=vp_data["payment_ref_no"],
#             payment_mode=vp_data["payment_mode"],
#             amount_payable=vp_data["amount_payable"],
#             payment_date=vp_data["payment_date"],
#             bill_id=bill_id,
#             bill_date=vp_data["bill_date"],
#             bill_serial=vp_data["bill_serial"],
#             amount_due=vp_data["amount_due"],
#             bill_amount=vp_data["bill_amount"],
#             balance_amount=vp_data["balance_amount"],
#             payment_serial=vp_data["payment_serial"],
#             amount_excess=vp_data["amount_excess"],
#             note=vp_data["note"],
#             form_type="Vendor Payment")
#             vped_id.save()
#             print("entry for payment made",vp_data,type(vp_data))


#             #2 Financial Transaction Prerequisites 
#             ## Credit Transaction 
#             ## SHould be added the amount TO_COA_ID 


#             FROM_COA =COA.objects.get(coa_id=vp_data["paid_through"])

         

          
# #endregion 
# #region Master Transaction Section

#             vendor_id=Vendor.objects.get(vendor_id=vp_data["vendor_id"]),        
#             TO_COA =COA.objects.get(company_id=company_id,account_name='Account Payables')     
#             print('""""""""""""',TO_COA)  
#             vpmast=MasterTransaction.objects.create(
#             L1detail_id=vped_id.pm_id,
#             L1detailstbl_name='Payment Made',
#             L2detail_id=From_Bank.bank_id,
#             L2detailstbl_name='BANK',
#             L3detail_id=bill_id.bill_id,
#             L3detailstbl_name='Bill',
#             main_module='Banking',
#             module='MonenyOut',
#             sub_module='VendorPayment',
#             transc_deatils='Vendor Payment',
#             banking_module_type=vp_data["transaction_module"],
#             journal_module_type='Payment Made',
#             trans_date=vp_data["payment_date"],
#             trans_status=vp_data["status"],
#             debit=vp_data["amount_payable"],
#             to_account=TO_COA.coa_id,
#             to_acc_type=TO_COA.account_type,
#             to_acc_head=TO_COA.account_head,
#             to_acc_subhead=TO_COA.account_subhead,
#             to_acc_name=TO_COA.account_name,
#             credit=vp_data['amount_payable'],
#             from_account=From_Bank.coa_id.coa_id,        
#             from_acc_type=From_Bank.coa_id.account_type,
#             from_acc_head=From_Bank.coa_id.account_head,
#             from_acc_subhead=From_Bank.coa_id.account_subhead,
#             from_acc_name=From_Bank.coa_id.account_name,
#             company_id=company_id,
#             vendor_id=vendor_id,
#             branch_id=branch_id)
#             vpmast.save()
            
#             #If payment is full then payment status will change unpaid to paid in Bill
#             balance_amount=vp_data["balance_amount"]
#             amount_excess=vp_data["amount_excess"]
#             #if bill_amount == balance_amount:
#             if balance_amount == 0:
#                 bill_id = Bill.objects.get(bill_id=vp_data["unpaindBill"]["bill_id"])       
#                 print('bill_id', bill_id)              
#                 bill_id.payment_status='paid'
#                 bill_id.save()
#                 print('bill status updated to ', bill_id.payment_status)

#             if amount_excess < 0:
#                 bill_id = Bill.objects.get(bill_id=vp_data["unpaindBill"]["bill_id"])
#                 print('bill id of else', bill_id)
#                 bill_id.amount_due = vp_data["balance_amount"]            
#                 bill_id.save()       
#                 print('bill amount due updated to ', bill_id.amount_due)

#             else:
#                 bill_id = Bill.objects.get(bill_id=vp_data["unpaindBill"]["bill_id"])
#                 print('bill id of else', bill_id)
#                 bill_id.amount_due = vp_data["balance_amount"]            
#                 bill_id.save()       
#                 print('bill amount due updated to ', bill_id.amount_due)
#         serializer =VendorPaymentSerializer(vped_id)         
#         return Response(serializer.data)

# # get VendorPayment by coaid

# @api_view(['GET'])
# def getvendorpaymentbankbycoaid(request,pk):
#    queryset = COA.objects.get(pk=pk)
#    serializer=COAVendorPaymentSerializer(queryset)
#    return Response(serializer.data)	

# # get CustomerPayment by coaid
# @api_view(['GET'])
# def getcustomerpaymentbankbycoaid(request,pk):
#    queryset = COA.objects.get(pk=pk)
#    serializer=COACustomerPaymentSerializer(queryset)
#    return Response(serializer.data)	  


# # get all transactions for banking
# class bankTransactionsGenericAPIView(viewsets.ModelViewSet):
#     queryset = COA.objects.all()
#     serializer_class = allbanktransactionserializer

#     def get(self, request, pk=None,**kwargs):
#         if pk:
#             return Response({
#                 'data' : self.retrieve(request, pk).data
#             })
#         return self.list(request)

# #get all transaction for banking in Master Transaction
# #Group By All Transaction Fields

# @api_view(['GET'])
# def getJRNLBankTransbyCOAID(self,from_to_id):

#         from_mast = MasterTransaction.objects.filter(from_account=from_to_id)

#         print('@@@@@@',from_mast)
#         to_mast = MasterTransaction.objects.filter(to_account=from_to_id)
#         all_transactions = from_mast | to_mast
#         if  len(from_mast) > 0 :      
#             from_df = pd.DataFrame(from_mast.values('L1detail_id','to_acc_type', 'to_acc_head', 'to_acc_subhead','to_acc_name',
#                                 'from_acc_type', 'from_acc_subhead','from_acc_head','from_acc_name','debit', 'credit','transc_deatils','trans_date','trans_status'))
#             print(from_df)
#             from_acc = from_df.groupby(['L1detail_id','from_acc_type', 'from_acc_head', 'from_acc_subhead','from_acc_name','transc_deatils','trans_date','trans_status',]).agg(
#             {'credit': 'sum'}).reset_index()
#             from_acc = from_acc.rename(columns={'L1detail_id':'L1detail_id',
#                                     'from_acc_type': 'acc_type', 'from_acc_head': 'acc_head', 'from_acc_subhead': 'acc_subhead','from_acc_name':'account_name','transc_deatils':'transc_deatils','trans_date':'trans_date','trans_status':'trans_status'}, inplace=False)
        
#         else:
#             from_acc = None

#         if len(to_mast) > 0:
#             to_df = pd.DataFrame(to_mast.values('L1detail_id','to_acc_type', 'to_acc_head', 'to_acc_subhead','to_acc_name',
#                                 'from_acc_type', 'from_acc_subhead','from_acc_head','from_acc_name','debit', 'credit','transc_deatils','trans_date','trans_status'))
#             print(to_df)
#             to_acc = to_df.groupby(['L1detail_id','to_acc_type', 'to_acc_head', 'to_acc_subhead','to_acc_name','transc_deatils','trans_date','trans_status',]).agg(
#                 { 'debit': 'sum'}).reset_index()
#             to_acc = to_acc.rename(columns={'L1detail_id':'L1detail_id',
#                                     'to_acc_type': 'acc_type', 'to_acc_head': 'acc_head', 'to_acc_subhead': 'acc_subhead','to_acc_name':'account_name','transc_deatils':'transc_deatils','trans_date':'trans_date','trans_status':'trans_status'}, inplace=False)
#         else:
#             to_acc = None
#         if from_acc is not None and to_acc is not None:
#             df_accounts = pd.concat([from_acc, to_acc])
#         elif from_acc is not None:
#             df_accounts = from_acc
#         elif to_acc is not None:
#             df_accounts = to_acc
#         else:
#             return Response("Data not found", status=404)
#         from_response = json.loads(df_accounts.to_json(orient='records'))
#         from_serializer = MasterTransactionSerializer(from_mast, many=True)
#         to_serializer= MasterTransactionSerializer(to_mast,many=True)
#         from_data=from_serializer.data
#         to_data=to_serializer.data
#         all_response = {
#                 'from_data': from_data,
#                 'to_data':to_data,
#                 'transaction': from_response,

#                 # 'to_transaction':to_response,
#             }
#         return Response(all_response) 


    

# class DTOAFileDownloadListAPIView(generics.ListAPIView):

#     def get(self, request, dtoa_id, format=None):
#         queryset = DTOA.objects.get(dtoa_id=dtoa_id)
#         file_handle = queryset.attach_file.path
#         if os.path.exists(file_handle):
#             document = open(file_handle, 'rb')
#             response = HttpResponse(FileWrapper(document), content_type='application/msword')
#             response['Content-Disposition'] = 'attachment; filename="%s"' % queryset.attach_file.name
#         else:
#             response=HttpResponse("File Not Found")
#         return response
    
    
    
