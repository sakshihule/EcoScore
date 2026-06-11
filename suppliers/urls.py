from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.supplier_dashboard, name='supplier_dashboard'),
    path('add-product/', views.add_product, name='add_product'),
]
