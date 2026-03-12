from django.urls import path
from . import views

urlpatterns = [
    path('sales/', views.sales_invoices_view, name='sales_invoices'),
    path('sales/create/', views.sales_invoice_create_view, name='sales_invoice_create'),
    path('sales-returns/', views.sales_returns_view, name='sales_returns'),
    path('sales-returns/create/', views.sales_return_create_view, name='sales_return_create'),
    path('purchases/', views.purchase_invoices_view, name='purchase_invoices'),
    path('purchases/create/', views.purchase_invoice_create_view, name='purchase_invoice_create'),
    path('purchase-returns/', views.purchase_returns_view, name='purchase_returns'),
    path('purchase-returns/create/', views.purchase_return_create_view, name='purchase_return_create'),
]
