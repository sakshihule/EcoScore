from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import models
from decimal import Decimal
from products.models import Product

@login_required
def supplier_dashboard(request):
    '''Supplier dashboard showing their products and statistics'''
    if request.user.role != 'supplier':
        messages.error(request, 'Access denied. Supplier account required.')
        return redirect('home')
    
    products = Product.objects.filter(supplier=request.user)
    avg_score = products.aggregate(avg=models.Avg('eco_score'))['avg'] or 0
    
    # Calculate additional metrics
    total_carbon = sum(float(p.carbon_footprint or 0) for p in products)
    recyclable_count = products.filter(is_recyclable=True).count()
    recyclable_percentage = round((recyclable_count / products.count() * 100), 1) if products.count() > 0 else 0
    
    # Eco score distribution
    excellent = products.filter(eco_score__gte=80).count()
    good = products.filter(eco_score__gte=60, eco_score__lt=80).count()
    fair = products.filter(eco_score__gte=40, eco_score__lt=60).count()
    poor = products.filter(eco_score__lt=40).count()
    
    context = {
        'products': products,
        'total_products': products.count(),
        'avg_eco_score': round(avg_score, 2),
        'total_carbon': round(total_carbon, 2),
        'recyclable_percentage': recyclable_percentage,
        'eco_distribution': {
            'excellent': excellent,
            'good': good,
            'fair': fair,
            'poor': poor
        },
        'eco_scores': [float(p.eco_score or 0) for p in products],
        'product_names': [p.name for p in products],
        'eco_gauge_remaining': round(100 - avg_score, 2),
    }
    return render(request, 'suppliers/dashboard.html', context)

@login_required
def add_product(request):
    '''Add new product page for suppliers'''
    if request.user.role != 'supplier':
        messages.error(request, 'Access denied. Supplier account required.')
        return redirect('home')
    
    if request.method == 'POST':
        try:
            product = Product.objects.create(
                name=request.POST['name'],
                product_type=request.POST['product_type'],
                description=request.POST.get('description', ''),
                price=Decimal(request.POST['price']),
                supplier=request.user,
                plastic_type=request.POST['plastic_type'],
                authentication_certificate=request.POST['authentication_certificate'],
                transport_mode=request.POST['transport_mode'],
                transport_cost=Decimal(request.POST['transport_cost']),
                fuel_type=request.POST['fuel_type'],
                is_recyclable=request.POST.get('is_recyclable') == 'on',
                carbon_footprint=Decimal(request.POST['carbon_footprint']),
            )
            messages.success(request, f'Product "{product.name}" added successfully with Eco-Score: {product.eco_score}!')
            return redirect('supplier_dashboard')
        except Exception as e:
            messages.error(request, f'Error adding product: {str(e)}')
    
    context = {
        'product_types': Product.PRODUCT_TYPE_CHOICES,
        'plastic_types': Product.PLASTIC_TYPE_CHOICES,
        'transport_modes': Product.TRANSPORT_MODE_CHOICES,
        'fuel_types': Product.FUEL_TYPE_CHOICES,
    }
    return render(request, 'suppliers/add_product.html', context)
