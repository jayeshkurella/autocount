from django.urls import include, path
from statement.views import *

urlpatterns = [

    path('banks/',BankView.as_view()),
    path('file-upload/',FileUploadView.as_view()),
    path('file-upload/<uuid:company_id>/',FileUploadView.as_view()),
    # path('transactions/',TransactionView.as_view()),
    path('transactions/<uuid:file_id>',TransactionOldView.as_view()),
    path('bank-transactions/<uuid:file_id>',TransactionView.as_view()),
    path('transaction-details/',TransactionDetailView.as_view()),
    path('transaction-details/<uuid:transaction_id>',TransactionDetailView.as_view()),

]