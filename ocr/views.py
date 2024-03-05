from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.authentication import TokenAuthentication
from ocr.models import Document

from rest_framework.parsers import MultiPartParser
# Create your views here.
class DocumentView(APIView):
    authentication_classes = [TokenAuthentication]
    parser_classes = [MultiPartParser]
    def post(self,request):

        files = request.FILES.getlist('files')
        company = request.data.get('company_id')
        if company:

            for file in files:
                filename = file.name
                binary_data = file.read()
                Document.objects.create(filename=filename,
                                        content=binary_data,
                                        company_id=company
                                       )
            return Response(status=201)
        return Response(status=400)