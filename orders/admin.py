from django.contrib import admin
from .models import Order, OrderProduct


class OrderProductInlineAdmin(admin.TabularInline):
    model = OrderProduct
    extra = 0  # Numero de formularios adicionales para agregar productos al pedido

class OrderAdmin(admin.ModelAdmin):
    model = Order
    inlines = [OrderProductInlineAdmin] # Permite agregar productos al pedido desde el admin de django
    #list_display = ('order_date', 'user') # Campos que se mostraran en la lista de productos en el admin de django
    #search_fields = ('user') # Campos por los que se podra buscar en el admin de django


#class OrderProduct(admin.ModelAdmin):
 #   model = OrderProduct
    #list_display = ('order', 'product', 'quantity') # Campos que se mostraran en la lista de productos en el admin de django
    #search_fields = ('order', 'product') # Campos por los que se podra buscar en el admin de django

admin.site.register(Order, OrderAdmin) # Nos permite hacer modificaciones desde el admin de django
