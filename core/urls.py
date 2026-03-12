from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_view, name='dashboard'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('settings/', views.settings_view, name='settings'),
    path('branches/', views.branches_view, name='branches'),
    path('financial-years/', views.financial_years_view, name='financial_years'),
    path('cashboxes/', views.cashboxes_view, name='cashboxes'),
]
