"""autocount URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path, re_path
from rest_framework_swagger.views import get_swagger_view

schema_view = get_swagger_view(title='Autocount API')

urlpatterns = [
    re_path(r'^$', schema_view),
    path('admin/', admin.site.urls),
    path('company/', include('company.urls')),
    path('coa/', include('coa.urls')),
    path('item/', include('item.urls')), 
    path('salescustomer/', include('salescustomer.urls')),
    path('purchase/', include('purchase.urls')),
    path('accounting/', include('accounting.urls')),
    path('banking/', include('banking.urls')),
    path('report/', include('report.urls')),
    # path('login/', include('login.urls')),
    path('report/', include('report.urls')),
    path('transaction/', include('transaction.urls')), 
    path('registration/', include('registration.urls')),
    path('statement/', include('statement.urls')),
 
]
