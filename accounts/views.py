from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import User
from suppliers.models import SupplierProfile
from retailers.models import RetailerProfile

def login_choice(request):
    """Page to choose login type"""
    return render(request, 'accounts/login_choice.html')

def supplier_login(request):
    """Supplier login/register page"""
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'login':
            username = request.POST.get('username')
            password = request.POST.get('password')
            user = authenticate(request, username=username, password=password)
            
            if user and user.role == 'supplier':
                login(request, user)
                return redirect('supplier_dashboard')
            else:
                messages.error(request, 'Invalid credentials or not a supplier account')
        
        elif action == 'register':
            username = request.POST.get('username')
            email = request.POST.get('email')
            password = request.POST.get('password')
            company_name = request.POST.get('company_name')
            
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Username already exists')
            else:
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password,
                    role='supplier',
                    company_name=company_name
                )
                SupplierProfile.objects.create(user=user)
                login(request, user)
                messages.success(request, 'Supplier account created successfully!')
                return redirect('supplier_dashboard')
    
    return render(request, 'accounts/supplier_login.html')

def retailer_login(request):
    '''Retailer login/register page'''
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'login':
            username = request.POST.get('username')
            password = request.POST.get('password')
            user = authenticate(request, username=username, password=password)
            
            if user and user.role == 'retailer':
                login(request, user)
                return redirect('retailer_dashboard')
            else:
                messages.error(request, 'Invalid credentials or not a retailer account')
        
        elif action == 'register':
            username = request.POST.get('username')
            email = request.POST.get('email')
            password = request.POST.get('password')
            store_name = request.POST.get('store_name')
            
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Username already exists')
            else:
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password,
                    role='retailer',
                    company_name=store_name
                )
                RetailerProfile.objects.create(user=user, store_name=store_name)
                login(request, user)
                messages.success(request, 'Retailer account created successfully!')
                return redirect('retailer_dashboard')
    
    return render(request, 'accounts/retailer_login.html')
