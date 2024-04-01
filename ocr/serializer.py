from rest_framework import serializers
from ocr.models import Document

class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = ['doc_id','filename', 'error', 'error_message','time_required','status']



class DocumentGetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = ['filename', 'error', 'error_message','time_required','status','result']