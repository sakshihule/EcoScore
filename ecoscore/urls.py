from django.contrib import admin
from django.urls import path, include
from products.views import homepage, product_detail, supplier_profile
from accounts.views import login_choice, supplier_login, retailer_login

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', homepage, name='home'),
    path('product/<int:product_id>/', product_detail, name='product_detail'),
    path('supplier/<int:supplier_id>/', supplier_profile, name='supplier_profile'),
    path('login/', login_choice, name='login_choice'),
    path('login/supplier/', supplier_login, name='supplier_login'),
    path('login/retailer/', retailer_login, name='retailer_login'),
    path('supplier/', include('suppliers.urls')),
    path('retailer/', include('retailers.urls')),
]
