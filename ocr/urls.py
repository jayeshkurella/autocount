from django.urls import  path
from ocr.views import DocumentView
urlpatterns = [
    path('upload/',DocumentView.as_view()),
]