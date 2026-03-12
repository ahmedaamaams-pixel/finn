from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required


SAMPLE_INVOICES = [
    {'id': 1, 'number': 'INV-001', 'date': '2026-03-10', 'customer': 'أحمد محمد علي', 'type': 'نقدي', 'total': '25,000', 'status': 'مؤكد'},
    {'id': 2, 'number': 'INV-002', 'date': '2026-03-11', 'customer': 'شركة النور', 'type': 'آجل', 'total': '18,500', 'status': 'مؤكد'},
    {'id': 3, 'number': 'INV-003', 'date': '2026-03-12', 'customer': 'محمد صالح', 'type': 'نقدي', 'total': '7,200', 'status': 'مسودة'},
]

SAMPLE_PURCHASES = [
    {'id': 1, 'number': 'PUR-001', 'date': '2026-03-08', 'supplier': 'شركة الأمل', 'ref': 'SUP-123', 'type': 'نقدي', 'total': '60,000', 'status': 'مؤكد'},
    {'id': 2, 'number': 'PUR-002', 'date': '2026-03-10', 'supplier': 'مؤسسة الخير', 'ref': 'SUP-456', 'type': 'آجل', 'total': '35,000', 'status': 'مؤكد'},
]


@login_required(login_url='login')
def sales_invoices_view(request):
    return render(request, 'invoices/sales_invoices.html', {'invoices': SAMPLE_INVOICES})


@login_required(login_url='login')
def sales_invoice_create_view(request):
    if request.method == 'POST':
        return redirect('sales_invoices')
    return render(request, 'invoices/sales_invoice_form.html', {'action': 'إضافة فاتورة مبيعات'})


@login_required(login_url='login')
def sales_returns_view(request):
    returns = [
        {'id': 1, 'number': 'RET-001', 'date': '2026-03-11', 'customer': 'أحمد محمد علي', 'ref_invoice': 'INV-001', 'total': '5,000', 'status': 'مؤكد'},
    ]
    return render(request, 'invoices/sales_returns.html', {'returns': returns})


@login_required(login_url='login')
def sales_return_create_view(request):
    if request.method == 'POST':
        return redirect('sales_returns')
    return render(request, 'invoices/sales_return_form.html', {'action': 'إضافة مرتجع مبيعات'})


@login_required(login_url='login')
def purchase_invoices_view(request):
    return render(request, 'invoices/purchase_invoices.html', {'invoices': SAMPLE_PURCHASES})


@login_required(login_url='login')
def purchase_invoice_create_view(request):
    if request.method == 'POST':
        return redirect('purchase_invoices')
    return render(request, 'invoices/purchase_invoice_form.html', {'action': 'إضافة فاتورة مشتريات'})


@login_required(login_url='login')
def purchase_returns_view(request):
    returns = [
        {'id': 1, 'number': 'PRET-001', 'date': '2026-03-09', 'supplier': 'شركة الأمل', 'ref_invoice': 'PUR-001', 'total': '10,000', 'status': 'مؤكد'},
    ]
    return render(request, 'invoices/purchase_returns.html', {'returns': returns})


@login_required(login_url='login')
def purchase_return_create_view(request):
    if request.method == 'POST':
        return redirect('purchase_returns')
    return render(request, 'invoices/purchase_return_form.html', {'action': 'إضافة مرتجع مشتريات'})
