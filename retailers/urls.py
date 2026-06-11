from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.retailer_dashboard, name='retailer_dashboard'),
    path('browse/', views.browse_products, name='browse_products'),
    path('purchase/<int:product_id>/', views.purchase_product, name='purchase_product'),
]
