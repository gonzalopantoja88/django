from django.contrib import admin
from .models import Product

class ProductAdmin(admin.ModelAdmin):
    model = Product
    list_display = ('name', 'price', 'available') # Campos que se mostraran en la lista de productos en el admin de django
    search_fields = ('name', 'description') # Campos por los que se podra buscar en el admin de django

admin.site.register(Product, ProductAdmin) # Nos permite hacer modificaciones desde el admin de django