from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    error = None
    if request.method == 'POST':
        user = authenticate(request, username=request.POST.get('username'), password=request.POST.get('password'))
        if user:
            auth_login(request, user)
            return redirect('dashboard')
        else:
            error = 'بيانات تسجيل الدخول غير صحيحة. يرجى المحاولة مرة أخرى.'
    return render(request, 'core/login.html', {'error': error})


def logout_view(request):
    auth_logout(request)
    return redirect('login')


@login_required(login_url='login')
def dashboard_view(request):
    context = {
        'total_revenue': '125,000',
        'total_expenses': '45,000',
        'net_profit': '80,000',
        'invoices_count': 48,
        'customers_count': 32,
    }
    return render(request, 'core/dashboard.html', context)


@login_required(login_url='login')
def settings_view(request):
    return render(request, 'core/settings.html')


@login_required(login_url='login')
def branches_view(request):
    branches = [
        {'id': 1, 'name': 'الفرع الرئيسي', 'code': 'MAIN', 'phone': '967770000001', 'active': True},
        {'id': 2, 'name': 'فرع صنعاء', 'code': 'SAN', 'phone': '967770000002', 'active': True},
    ]
    return render(request, 'core/branches.html', {'branches': branches})


@login_required(login_url='login')
def financial_years_view(request):
    years = [
        {'id': 1, 'name': 'السنة المالية 2024', 'start': '2024-01-01', 'end': '2024-12-31', 'status': 'مفتوح'},
        {'id': 2, 'name': 'السنة المالية 2025', 'start': '2025-01-01', 'end': '2025-12-31', 'status': 'مفتوح'},
    ]
    return render(request, 'core/financial_years.html', {'years': years})


@login_required(login_url='login')
def cashboxes_view(request):
    boxes = [
        {'id': 1, 'name': 'الصندوق الرئيسي', 'branch': 'الرئيسي', 'balance': '50,000', 'active': True},
        {'id': 2, 'name': 'صندوق صنعاء', 'branch': 'فرع صنعاء', 'balance': '15,000', 'active': True},
    ]
    return render(request, 'core/cashboxes.html', {'boxes': boxes})
