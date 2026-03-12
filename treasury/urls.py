from django.urls import path
from . import views

urlpatterns = [
    path('receipt-bonds/', views.receipt_bonds_view, name='receipt_bonds'),
    path('receipt-bonds/create/', views.receipt_bond_create_view, name='receipt_bond_create'),
    path('payment-bonds/', views.payment_bonds_view, name='payment_bonds'),
    path('payment-bonds/create/', views.payment_bond_create_view, name='payment_bond_create'),
]
