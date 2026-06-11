from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import models
from products.models import Product
from .models import Purchase

@login_required
def retailer_dashboard(request):
    """Retailer dashboard showing purchases and statistics"""
    if request.user.role != 'retailer':
        messages.error(request, 'Access denied. Retailer account required.')
        return redirect('home')
    
    purchases = Purchase.objects.filter(retailer=request.user)
    
    # Calculate average eco-score
    if purchases.exists():
        total_score = sum(p.product.eco_score * p.quantity for p in purchases)
        total_quantity = sum(p.quantity for p in purchases)
        avg_score = round(total_score / total_quantity, 2) if total_quantity > 0 else 0
    else:
        avg_score = 0
    
    # Additional metrics
    total_spent = sum(float(p.total_price or 0) for p in purchases)
    eco_friendly_purchases = purchases.filter(product__eco_score__gte=70).count()
    eco_percentage = round((eco_friendly_purchases / purchases.count() * 100), 1) if purchases.count() > 0 else 0
    
    # Recent purchases for chart
    recent_purchases = purchases.order_by('-purchase_date')[:10]
    purchase_dates = [p.purchase_date.strftime('%m/%d') for p in recent_purchases]
    purchase_amounts = [float(p.total_price or 0) for p in recent_purchases]
    
    context = {
        'purchases': purchases,
        'total_purchases': purchases.count(),
        'avg_eco_score': avg_score,
        'total_spent': round(total_spent, 2),
        'eco_percentage': eco_percentage,
        'purchase_dates': purchase_dates,
        'purchase_amounts': purchase_amounts,
        'eco_gauge_remaining': round(100 - avg_score, 2),
    }
    return render(request, 'retailers/dashboard.html', context)

@login_required
def browse_products(request):
    """Browse all available products from suppliers"""
    if request.user.role != 'retailer':
        messages.error(request, 'Access denied. Retailer account required.')
        return redirect('home')
    
    products = Product.objects.all().order_by('-eco_score')
    
    context = {
        'products': products,
    }
    return render(request, 'retailers/browse.html', context)

@login_required
def purchase_product(request, product_id):
    """Purchase a product"""
    if request.user.role != 'retailer':
        messages.error(request, 'Access denied. Retailer account required.')
        return redirect('home')
    
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        
        Purchase.objects.create(
            retailer=request.user,
            product=product,
            quantity=quantity
        )
        
        messages.success(request, f'Successfully purchased {quantity}x {product.name}!')
        return redirect('retailer_dashboard')
    
    return redirect('browse_products')
