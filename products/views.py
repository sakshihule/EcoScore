from django.shortcuts import render, get_object_or_404
from django.db.models import Avg, Count
from django.core.paginator import Paginator
from .models import Product
from accounts.models import User

def homepage(request):
    """Customer homepage showing products, suppliers, and statistics"""
    # Get filter parameters
    category_filter = request.GET.get('category', '')
    search_query = request.GET.get('search', '')
    sort_by = request.GET.get('sort', '-eco_score')
    
    # Filter products
    products = Product.objects.all()
    
    if category_filter:
        products = products.filter(product_type=category_filter)
    
    if search_query:
        products = products.filter(
            name__icontains=search_query
        ) | products.filter(
            supplier__username__icontains=search_query
        ) | products.filter(
            supplier__company_name__icontains=search_query
        )
    
    # Sort products
    sort_options = {
        'eco_score_high': '-eco_score',
        'eco_score_low': 'eco_score',
        'price_low': 'price',
        'price_high': '-price',
        'newest': '-created_at',
    }
    products = products.order_by(sort_options.get(sort_by, '-eco_score'))
    
    # Pagination (15 products per page)
    paginator = Paginator(products, 15)
    page_number = request.GET.get('page')
    products_page = paginator.get_page(page_number)
    
    suppliers = User.objects.filter(role='supplier')
    
    # Statistics
    total_products = Product.objects.count()
    total_suppliers = suppliers.count()
    recyclable_products = Product.objects.filter(is_recyclable=True).count()
    avg_eco_score = Product.objects.aggregate(Avg('eco_score'))['eco_score__avg'] or 0
    
    # Get all categories
    categories = Product.PRODUCT_TYPE_CHOICES
    
    # Count products per category
    category_counts = {}
    for cat_value, cat_label in categories:
        count = Product.objects.filter(product_type=cat_value).count()
        if count > 0:
            category_counts[cat_label] = {'value': cat_value, 'count': count}
    
    context = {
        'products': products_page,
        'suppliers': suppliers,
        'categories': categories,
        'category_counts': category_counts,
        'selected_category': category_filter,
        'search_query': search_query,
        'selected_sort': sort_by,
        'total_products': total_products,
        'total_suppliers': total_suppliers,
        'recyclable_products': recyclable_products,
        'avg_eco_score': round(avg_eco_score, 1),
    }
    
    return render(request, 'home.html', context)

def product_detail(request, product_id):
    """Product detail page"""
    product = get_object_or_404(Product, id=product_id)
    
    # Get similar products from same category
    similar_products = Product.objects.filter(
        product_type=product.product_type
    ).exclude(id=product.id).order_by('-eco_score')[:4]
    
    context = {
        'product': product,
        'similar_products': similar_products,
    }
    
    return render(request, 'products/detail.html', context)

def supplier_profile(request, supplier_id):
    """Supplier profile page"""
    supplier = get_object_or_404(User, id=supplier_id, role='supplier')
    products = Product.objects.filter(supplier=supplier).order_by('-eco_score')
    
    # Supplier statistics
    total_products = products.count()
    avg_eco_score = products.aggregate(Avg('eco_score'))['eco_score__avg'] or 0
    recyclable_count = products.filter(is_recyclable=True).count()
    
    context = {
        'supplier': supplier,
        'products': products,
        'total_products': total_products,
        'avg_eco_score': round(avg_eco_score, 1),
        'recyclable_count': recyclable_count,
    }
    
    return render(request, 'suppliers/profile.html', context)
