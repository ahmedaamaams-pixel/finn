from django.urls import path
from . import views

urlpatterns = [
    path('chart-of-accounts/', views.chart_of_accounts_view, name='chart_of_accounts'),
    path('customers/', views.customers_view, name='customers'),
    path('customers/create/', views.customer_create_view, name='customer_create'),
    path('customers/<int:pk>/edit/', views.customer_edit_view, name='customer_edit'),
    path('suppliers/', views.suppliers_view, name='suppliers'),
    path('suppliers/create/', views.supplier_create_view, name='supplier_create'),
    path('cost-centers/', views.cost_centers_view, name='cost_centers'),
    path('sales-reps/', views.sales_reps_view, name='sales_reps'),
]
