from django.contrib import admin
from .models import RetailerProfile, Purchase

# Register your models here.

@admin.register(RetailerProfile)
class RetailerProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'store_name', 'business_license', 'get_average_eco_score']
    search_fields = ['user__username', 'store_name']

@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ['retailer', 'product', 'quantity', 'total_price', 'purchase_date']
    list_filter = ['purchase_date']
    search_fields = ['retailer__username', 'product__name']
    readonly_fields = ['total_price', 'purchase_date']
