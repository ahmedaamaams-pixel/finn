from django.urls import path
from . import views

urlpatterns = [
    path('warehouses/', views.warehouses_view, name='warehouses'),
    path('item-categories/', views.item_categories_view, name='item_categories'),
    path('items/', views.items_view, name='items'),
    path('items/create/', views.item_create_view, name='item_create'),
    path('items/<int:pk>/edit/', views.item_edit_view, name='item_edit'),
    path('units/', views.units_view, name='units'),
]
