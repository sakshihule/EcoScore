from django.db import models
from django.conf import settings

# Create your models here.

class Product(models.Model):
    PRODUCT_TYPE_CHOICES = (
        ('bottles', 'Bottles'),
        ('containers', 'Containers'),
        ('packaging', 'Packaging'),
        ('bags', 'Bags'),
        ('utensils', 'Utensils'),
        ('other', 'Other'),
    )
    
    PLASTIC_TYPE_CHOICES = (
        ('PET', 'PET (Polyethylene Terephthalate)'),
        ('HDPE', 'HDPE (High-Density Polyethylene)'),
        ('PVC', 'PVC (Polyvinyl Chloride)'),
        ('LDPE', 'LDPE (Low-Density Polyethylene)'),
        ('PP', 'PP (Polypropylene)'),
        ('PS', 'PS (Polystyrene)'),
        ('OTHER', 'Other Plastics'),
    )
    
    TRANSPORT_MODE_CHOICES = (
        ('truck', 'Truck'),
        ('ship', 'Ship'),
        ('train', 'Train'),
        ('air', 'Air'),
    )
    
    FUEL_TYPE_CHOICES = (
        ('diesel', 'Diesel'),
        ('petrol', 'Petrol'),
        ('electric', 'Electric'),
        ('cng', 'CNG'),
        ('lng', 'LNG'),
    )
    
    # Basic Information
    name = models.CharField(max_length=255)
    product_type = models.CharField(max_length=50, choices=PRODUCT_TYPE_CHOICES)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    supplier = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='products', limit_choices_to={'role': 'supplier'})
    
    # Eco-Score Related Fields
    plastic_type = models.CharField(max_length=10, choices=PLASTIC_TYPE_CHOICES)
    authentication_certificate = models.CharField(max_length=500, help_text="Certificate number or document")
    
    # Transportation
    transport_mode = models.CharField(max_length=20, choices=TRANSPORT_MODE_CHOICES)
    transport_cost = models.DecimalField(max_digits=10, decimal_places=2, help_text="Cost in Rupees")
    fuel_type = models.CharField(max_length=20, choices=FUEL_TYPE_CHOICES)
    
    # Environmental Impact
    is_recyclable = models.BooleanField(default=False)
    carbon_footprint = models.DecimalField(max_digits=10, decimal_places=2, help_text="CO2 emissions in kg")
    
    # Calculated Eco-Score
    eco_score = models.DecimalField(max_digits=5, decimal_places=2, default=0, editable=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def calculate_eco_score(self):
        """
        Calculate eco-score based on various environmental factors.
        Score ranges from 0-100, where 100 is the best (most eco-friendly).
        """
        score = 0
        
        # 1. Plastic Type Score (30 points)
        plastic_scores = {
            'PET': 25,      # Highly recyclable
            'HDPE': 24,     # Recyclable and safe
            'PP': 22,       # Recyclable
            'LDPE': 18,     # Less recyclable
            'PS': 12,       # Difficult to recycle
            'PVC': 8,       # Environmental concerns
            'OTHER': 10,    # Unknown
        }
        score += plastic_scores.get(self.plastic_type, 10)
        
        # 2. Recyclability (20 points)
        if self.is_recyclable:
            score += 20
        
        # 3. Transportation Impact (25 points)
        transport_scores = {
            'electric': 25,
            'train': 20,
            'ship': 18,
            'truck': 12,
            'air': 5,
        }
        score += transport_scores.get(self.transport_mode, 10)
        
        # 4. Fuel Type Impact (15 points)
        fuel_scores = {
            'electric': 15,
            'cng': 12,
            'lng': 10,
            'diesel': 6,
            'petrol': 4,
        }
        score += fuel_scores.get(self.fuel_type, 5)
        
        # 5. Carbon Footprint (10 points) - inverse relationship
        # Lower carbon footprint = higher score
        if self.carbon_footprint <= 1:
            score += 10
        elif self.carbon_footprint <= 5:
            score += 8
        elif self.carbon_footprint <= 10:
            score += 6
        elif self.carbon_footprint <= 20:
            score += 4
        else:
            score += 2
        
        return round(score, 2)
    
    def save(self, *args, **kwargs):
        # Auto-calculate eco-score before saving
        self.eco_score = self.calculate_eco_score()
        super().save(*args, **kwargs)
    
    def get_eco_rating(self):
        """Get textual rating based on eco-score"""
        if self.eco_score >= 80:
            return "Excellent"
        elif self.eco_score >= 60:
            return "Good"
        elif self.eco_score >= 40:
            return "Fair"
        else:
            return "Poor"
    
    def __str__(self):
        return f"{self.name} (Score: {self.eco_score})"
    
    class Meta:
        ordering = ['-eco_score', '-created_at']
