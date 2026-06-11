from django.contrib import admin
from .models import SupplierProfile

# Register your models here.

@admin.register(SupplierProfile)
class SupplierProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'business_license', 'years_in_business', 'get_average_eco_score']
    search_fields = ['user__username', 'business_license']
