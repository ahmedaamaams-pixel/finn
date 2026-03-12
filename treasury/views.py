from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required


SAMPLE_RECEIPTS = [
    {'id': 1, 'number': 50, 'date': '2026-03-10', 'account': 'أحمد محمد علي', 'treasury': 'الصندوق الرئيسي', 'amount': '12,500', 'statement': 'لكم دفعة من الحساب', 'branch': 'الرئيسي'},
    {'id': 2, 'number': 51, 'date': '2026-03-11', 'account': 'شركة النور', 'treasury': 'الصندوق الرئيسي', 'amount': '8,000', 'statement': 'سداد رصيد مستحق', 'branch': 'الرئيسي'},
]

SAMPLE_PAYMENTS = [
    {'id': 1, 'number': 30, 'date': '2026-03-09', 'account': 'شركة الأمل', 'treasury': 'الصندوق الرئيسي', 'amount': '25,000', 'statement': 'دفعة موردين', 'branch': 'الرئيسي'},
]


@login_required(login_url='login')
def receipt_bonds_view(request):
    return render(request, 'treasury/receipt_bonds.html', {'bonds': SAMPLE_RECEIPTS})


@login_required(login_url='login')
def receipt_bond_create_view(request):
    if request.method == 'POST':
        return redirect('receipt_bonds')
    return render(request, 'treasury/receipt_bond_form.html', {'action': 'إضافة سند قبض'})


@login_required(login_url='login')
def payment_bonds_view(request):
    return render(request, 'treasury/payment_bonds.html', {'bonds': SAMPLE_PAYMENTS})


@login_required(login_url='login')
def payment_bond_create_view(request):
    if request.method == 'POST':
        return redirect('payment_bonds')
    return render(request, 'treasury/payment_bond_form.html', {'action': 'إضافة سند صرف'})
