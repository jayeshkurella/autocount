"""api URL Configuration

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
    1. Import the include() function: from django.urls import include, pathgetitemstockreport
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import include, path
from rest_framework import routers
from item.viewsets import *
from .views import *
router = routers.SimpleRouter()
# Cretaing the Item 
router.register('additem', itemViewSet)
#Creating the manual adjustment 
#Inventory Item It can adjust means item stock item ,item rate etc
router.register('addajustment', AdjustmentViewSet)



urlpatterns = [

    path('', include(router.urls)),
    path('test-item/<uuid:item_id>/,',TestUpdateView.as_view(),name='update_item'),
    path('edit-item/<uuid:pk>/', ItemUpdateView.as_view()),
    # get the all item in item tabel
    path('getitem', itemList.as_view()),
    #path('getitem', views.itemCreation, name='item'),
    #path('getitemshort', views.ShortItemDetails, name='item'),
    path('getitemshortbycompanyid/<uuid:comp_id>/', getitemshortbycompanyid, name='item'),
    path('getitemshortAllbycompanyid/<uuid:comp_id>/<uuid:branch_id>/',ShortItemAll),
    #get the item short by company id wise
    path('getitemshortpaginationbycompanyid/<uuid:comp_id>/<uuid:branch_id>/', getitemshortpaginationbycompanyid, name='item'),
    # get the item in item id wise
    path('getitembyid/<uuid:pk>/', itemDetail, name='getitembyid'),
    #updating the a item by id wise
    path('UpdateById/<uuid:pk>/', itemUpdate, name='UpdateById'),
    #this is the basic inventory managemnt methods to check and exolre the methods
    #Inventory item report in first item in firts out to check the item and stock tables
    path('getfifostockdetailsbyitemid/<uuid:item_id>/', getFIFOstock_details, name='FIFOStock_Details'),
    #Inventort item report in Last in first out check the item and stock tables 
    path('getlifostockdetailsbyitemid/<uuid:item_id>/', getLIFOstock_details, name='LIFOStock_Details'),
    #Weightd Avarage cost api its inventory methos in inventory section
    path('getwacstockdetailsbyitemid/<uuid:item_id>/', getWACstock_details, name='WACStock_Details'),
    #item stock report to chekc stock in and stock out
    path('getitemstockreport/<from_date>/<to_date>/<uuid:comp_id>/<uuid:branch_id>/', getitemstockreport, name='getitemstockreport'),
    #geting the only item stock amount value
    path('getitemamountvalue/<uuid:item_id>/', getstockitemamountvalue, name='getstockitemamountvalue'),
    #addjustment short by company id wise
    path('addjustmentshortbycompanyid/<uuid:company_id>/<uuid:branch_id>/', adjustmentshortbycompanyid, name='adjustmentshortbycompanyid'),
    #Stock adjustment full view 
    path('fullviewadj/<uuid:adj_id>/',addjustmentfullview, name='addjustmentfullview'),
    #Inventory valutiion 
    path('getstockiteminventoyvalution/<uuid:item_id>/', getstockiteminventoyvalution, name='getstockiteminventoyvalution'),
    path('getItemDetailsByItemName/<uuid:company_id>/<uuid:branch_id>/<str:name>/', getItemDetailsByItemName, name='getItemDetailsByItemName'),
    path('getItemDetailsByItemCatagory/<uuid:company_id>/<uuid:branch_id>/<str:item_category>/', getItemDetailsByItemCatagory, name='getItemDetailsByItemCatagory'),
    path('getAdjustmentDetailsByItemName/<uuid:company_id>/<str:name>/', getAdjustmentDetailsByItemName, name='getAdjustmentDetailsByItemName'),
    path('getAdjustmentDetailsBystatus/<str:track_inventory>/', getAdjustmentDetailsBystatus, name='getAdjustmentDetailsBystatus'),
    path('getAdjustmentDetailsByReference/<uuid:company_id>/<uuid:branch_id>/<str:reference>/', getAdjustmentDetailsByReference),
    path('getAdjustmentDetailsByType/<uuid:company_id>/<uuid:branch_id>/<str:typ>/', getAdjustmentDetailsByType),
]
