from django.contrib import admin
from .models import Product

# Register your models here.

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'supplier', 'product_type', 'eco_score', 'get_eco_rating', 'price', 'is_recyclable']
    list_filter = ['product_type', 'plastic_type', 'is_recyclable', 'transport_mode']
    search_fields = ['name', 'supplier__username']
    readonly_fields = ['eco_score', 'created_at', 'updated_at']
