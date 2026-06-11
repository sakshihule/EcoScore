from django.db import models
from django.conf import settings
from products.models import Product

# Create your models here.

class RetailerProfile(models.Model):
    """Extended profile for retailers"""
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='retailer_profile', limit_choices_to={'role': 'retailer'})
    business_license = models.CharField(max_length=255, blank=True, null=True)
    store_name = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def get_average_eco_score(self):
        """Calculate average eco-score of all purchased products"""
        purchases = self.user.purchases.all()
        if purchases.exists():
            total_score = sum(p.product.eco_score * p.quantity for p in purchases)
            total_quantity = sum(p.quantity for p in purchases)
            if total_quantity > 0:
                return round(total_score / total_quantity, 2)
        return 0
    
    def __str__(self):
        return f"{self.user.username} - Retailer Profile"


class Purchase(models.Model):
    """Track retailer purchases from suppliers"""
    retailer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='purchases', limit_choices_to={'role': 'retailer'})
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='purchases')
    quantity = models.IntegerField(default=1)
    total_price = models.DecimalField(max_digits=12, decimal_places=2)
    purchase_date = models.DateTimeField(auto_now_add=True)
    
    def save(self, *args, **kwargs):
        # Auto-calculate total price
        self.total_price = self.product.price * self.quantity
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.retailer.username} purchased {self.quantity}x {self.product.name}"
    
    class Meta:
        ordering = ['-purchase_date']
