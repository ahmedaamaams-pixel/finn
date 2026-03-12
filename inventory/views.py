from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required


@login_required(login_url='login')
def warehouses_view(request):
    warehouses = [
        {'id': 1, 'name': 'المخزن الرئيسي', 'branch': 'الرئيسي', 'phone': '967770000001', 'address': 'صنعاء', 'active': True},
        {'id': 2, 'name': 'مخزن صنعاء 2', 'branch': 'فرع صنعاء', 'phone': '967770000002', 'address': 'صنعاء - الحي التجاري', 'active': True},
    ]
    return render(request, 'inventory/warehouses.html', {'warehouses': warehouses})


@login_required(login_url='login')
def item_categories_view(request):
    categories = [
        {'id': 1, 'name': 'المواد الغذائية', 'code': 'CAT-001', 'items_count': 45},
        {'id': 2, 'name': 'الإلكترونيات', 'code': 'CAT-002', 'items_count': 23},
        {'id': 3, 'name': 'المواد المكتبية', 'code': 'CAT-003', 'items_count': 12},
    ]
    return render(request, 'inventory/item_categories.html', {'categories': categories})


@login_required(login_url='login')
def items_view(request):
    items = [
        {'id': 1, 'code': 'ITEM-001', 'barcode': '6281234567890', 'name': 'أرز بسمتي 5 كيلو', 'type': 'مخزني', 'category': 'المواد الغذائية', 'unit': 'كيس', 'qty': 150, 'active': True},
        {'id': 2, 'code': 'ITEM-002', 'barcode': '6281234567891', 'name': 'زيت نباتي 1 لتر', 'type': 'مخزني', 'category': 'المواد الغذائية', 'unit': 'زجاجة', 'qty': 200, 'active': True},
        {'id': 3, 'code': 'ITEM-003', 'barcode': '', 'name': 'خدمة التوصيل', 'type': 'خدمي', 'category': 'الخدمات', 'unit': 'عملية', 'qty': 0, 'active': True},
    ]
    return render(request, 'inventory/items.html', {'items': items})


@login_required(login_url='login')
def item_create_view(request):
    if request.method == 'POST':
        return redirect('items')
    return render(request, 'inventory/item_form.html', {'action': 'إضافة'})


@login_required(login_url='login')
def item_edit_view(request, pk):
    if request.method == 'POST':
        return redirect('items')
    item = {'id': pk, 'code': 'ITEM-001', 'barcode': '6281234567890', 'name': 'أرز بسمتي 5 كيلو', 'type': 'stock', 'category': 1, 'unit': 'كيس', 'retail_price': 3500, 'wholesale_price': 3300, 'cost_price': 3000, 'tax': 'none', 'active': True}
    return render(request, 'inventory/item_form.html', {'action': 'تعديل', 'item': item})


@login_required(login_url='login')
def units_view(request):
    units = [
        {'id': 1, 'name': 'قطعة', 'code': 'PCS', 'active': True},
        {'id': 2, 'name': 'كيلوغرام', 'code': 'KG', 'active': True},
        {'id': 3, 'name': 'لتر', 'code': 'LTR', 'active': True},
        {'id': 4, 'name': 'صندوق', 'code': 'BOX', 'active': True},
    ]
    return render(request, 'inventory/units.html', {'units': units})
