from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from statement.models import *
from statement.serializers import *
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from statement.tasks import parseStatement
import threading
# Create your views here.

def background_task(file, bank, id):
    parseStatement(file, bank, id)

class BankView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self,request):
        data = Bank.objects.all()
        serializer = BankSerializer(data=data, many=True)
        serializer.is_valid()
        return Response(serializer.data)


class FileUploadView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self,request,company_id,filename=None,bank_name=None):
        limit = int(request.GET.get('limit', 10))  # Default limit is 10 if not provided
        offset = int(request.GET.get('offset', 0))  # Default offset is 0 if not provided
        if filename and company_id:
            data = FileUpload.objects.filter(company_id=company_id,filename__icontains=filename)[offset:offset + limit]
        elif company_id and bank_name:
            data = FileUpload.objects.filter(company_id=company_id, bank_id__name__icontains=bank_name)[offset:offset + limit]
        elif company_id:
            data = FileUpload.objects.filter(company_id=company_id)[offset:offset + limit]
            # Build the response links for pagination
        else:
            return Response(status=400)

        url = str(request.build_absolute_uri()).split("?")[0]
        response = {
            'next': url + f"?limit={limit}&offset={offset + limit}",
            'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
            "count": FileUpload.objects.filter(company_id=company_id).count()
        }

        serializer = FileUploadSerializer(data=data, many=True)
        serializer.is_valid()
        response['results'] = serializer.data
        return Response(response)


    def post(self,request):
        print(request.data)
        bank = request.data.pop('bank')
        bank_obj = Bank.objects.get(name=bank[0])
        data = request.data
        data['bank_id'] = bank_obj.bank_id
        data['user_id'] = request.user.id
        file = data['file']
        serializer = FileUploadSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        id = serializer.data['file_id']
        company = serializer.data['company_id']

        print(file,bank,id,company)
        # test.delay("hi")
        parseStatement(file, bank, id,company)
        # thread = threading.Thread(target=background_task,args=(file,bank,id))
        # thread.start()
        return Response({"message":"successful parsed"},status=status.HTTP_201_CREATED)


class TransactionOldView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self,request,file_id=None):
        if file_id:
            file_obj = FileUpload.objects.get(file_id=file_id)
            data = file_obj.transactions.filter(paid=False)
            serializer = TransactionSerializer(data=data, many=True)
            serializer.is_valid()
            return Response(serializer.data)
        data = Transaction.objects.all()
        serializer = TransactionSerializer(data=data,many=True)
        serializer.is_valid()
        return Response(serializer.data)

    def post(self,request):
        serializer = TransactionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(status=status.HTTP_201_CREATED)


class TransactionView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self,request,file_id=None):
        limit = int(request.GET.get('limit', 10))  # Default limit is 10 if not provided
        offset = int(request.GET.get('offset', 0))  # Default offset is 0 if not provided

        # Build the response links for pagination
        url = str(request.build_absolute_uri()).split("?")[0]

        file_obj = FileUpload.objects.get(file_id=file_id)
        response = {
            'next': url + f"?limit={limit}&offset={offset + limit}",
            'previous': url + f"?limit={limit}&offset={offset - limit}" if offset > 0 else None,
            "count": file_obj.transactions.filter(paid=False).count()
        }
        data = file_obj.transactions.filter(paid=False)[offset:offset + limit]
        serializer = TransactionSerializer(data=data, many=True)
        serializer.is_valid()
        response['results'] = serializer.data
        return Response(response)


    def post(self,request):
        serializer = TransactionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(status=status.HTTP_201_CREATED)

class TransactionDetailView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, transaction_id=None):
        obj = Transaction.objects.get(transaction_id=transaction_id)
        data = obj.transaction_details.all()
        serializer = TransactionDetailSerializer(data=data, many=True)
        serializer.is_valid()
        return Response(serializer.data)

    def post(self,request):
        print(request.data)
        serializer = TransactionDetailSerializer(data=request.data)
        valid = serializer.is_valid()
        print(serializer.errors)
        if valid:
            serializer.save()
            return Response(status=status.HTTP_201_CREATED)
        return Response(status=status.HTTP_400_BAD_REQUEST)