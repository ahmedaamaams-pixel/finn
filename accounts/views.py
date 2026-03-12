from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required


@login_required(login_url='login')
def chart_of_accounts_view(request):
    tree = [
        {'code': '1', 'name': 'الأصول', 'type': 'debit', 'balance': '500,000', 'children': [
            {'code': '11', 'name': 'الأصول الثابتة', 'balance': '200,000'},
            {'code': '12', 'name': 'الأصول المتداولة', 'balance': '300,000'},
        ]},
        {'code': '2', 'name': 'الخصوم', 'type': 'credit', 'balance': '150,000', 'children': [
            {'code': '21', 'name': 'الخصوم الثابتة', 'balance': '80,000'},
            {'code': '22', 'name': 'الخصوم المتداولة', 'balance': '70,000'},
        ]},
        {'code': '3', 'name': 'المصروفات', 'type': 'debit', 'balance': '45,000', 'children': [
            {'code': '31', 'name': 'مصروفات النشاط التجاري', 'balance': '25,000'},
            {'code': '32', 'name': 'مصروفات إدارية', 'balance': '20,000'},
        ]},
        {'code': '4', 'name': 'الإيرادات', 'type': 'credit', 'balance': '125,000', 'children': [
            {'code': '41', 'name': 'إيرادات النشاط التجاري', 'balance': '100,000'},
            {'code': '42', 'name': 'إيرادات أخرى', 'balance': '25,000'},
        ]},
    ]
    return render(request, 'accounts/chart_of_accounts.html', {'tree': tree})


@login_required(login_url='login')
def customers_view(request):
    customers = [
        {'id': 1, 'name': 'أحمد محمد علي', 'phone': '967770001001', 'balance': '12,500', 'balance_type': 'مدين', 'active': True},
        {'id': 2, 'name': 'شركة النور للتجارة', 'phone': '967770001002', 'balance': '5,000', 'balance_type': 'دائن', 'active': True},
        {'id': 3, 'name': 'محمد صالح', 'phone': '967770001003', 'balance': '0', 'balance_type': 'متزن', 'active': False},
    ]
    return render(request, 'accounts/customers.html', {'customers': customers})


@login_required(login_url='login')
def customer_create_view(request):
    if request.method == 'POST':
        # In a full implementation, this would save to Firebase
        return redirect('customers')
    return render(request, 'accounts/customer_form.html', {'action': 'إضافة'})


@login_required(login_url='login')
def customer_edit_view(request, pk):
    customer = {'id': pk, 'name': 'أحمد محمد علي', 'phone': '967770001001', 'address': 'صنعاء - شارع التحرير', 'notes': '', 'balance': 12500, 'balance_type': 'debit', 'active': True}
    if request.method == 'POST':
        return redirect('customers')
    return render(request, 'accounts/customer_form.html', {'action': 'تعديل', 'customer': customer})


@login_required(login_url='login')
def suppliers_view(request):
    suppliers = [
        {'id': 1, 'name': 'شركة الأمل للاستيراد', 'phone': '967770002001', 'balance': '30,000', 'balance_type': 'دائن', 'category': 'موردو المواد', 'active': True},
        {'id': 2, 'name': 'مؤسسة الخير', 'phone': '967770002002', 'balance': '8,500', 'balance_type': 'مدين', 'category': 'موردو الخدمات', 'active': True},
    ]
    return render(request, 'accounts/suppliers.html', {'suppliers': suppliers})


@login_required(login_url='login')
def supplier_create_view(request):
    if request.method == 'POST':
        return redirect('suppliers')
    return render(request, 'accounts/supplier_form.html', {'action': 'إضافة'})


@login_required(login_url='login')
def cost_centers_view(request):
    centers = [
        {'id': 1, 'name': 'المركز الرئيسي', 'code': 'CC-001', 'active': True},
        {'id': 2, 'name': 'مركز المبيعات', 'code': 'CC-002', 'active': True},
    ]
    return render(request, 'accounts/cost_centers.html', {'centers': centers})


@login_required(login_url='login')
def sales_reps_view(request):
    reps = [
        {'id': 1, 'name': 'محمد علي', 'phone': '967770003001', 'commission': '5%', 'active': True},
        {'id': 2, 'name': 'أحمد حسن', 'phone': '967770003002', 'commission': '3%', 'active': True},
    ]
    return render(request, 'accounts/sales_reps.html', {'reps': reps})
