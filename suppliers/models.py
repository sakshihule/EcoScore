from django.db import models
from django.conf import settings

# Create your models here.

class SupplierProfile(models.Model):
    """Extended profile for suppliers"""
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='supplier_profile', limit_choices_to={'role': 'supplier'})
    business_license = models.CharField(max_length=255, blank=True, null=True)
    certification = models.CharField(max_length=500, blank=True, null=True)
    years_in_business = models.IntegerField(default=0)
    description = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def get_average_eco_score(self):
        """Calculate average eco-score of all products"""
        products = self.user.products.all()
        if products.exists():
            total_score = sum(p.eco_score for p in products)
            return round(total_score / products.count(), 2)
        return 0
    
    def __str__(self):
        return f"{self.user.username} - Supplier Profile"
