from django.db import models
from django.contrib.auth.models import User 
from products.models import Product


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    order_date = models.DateTimeField(auto_now_add=True) # Crea fecha y hora de creación del pedido automaticamente al crear un pedido

    def __str__(self):
        return f"Pedido: {self.id} - Usuario: {self.user.username}"


class OrderProduct(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.PROTECT) # Si se elimina un producto, no se eliminan los pedidos que lo contienen
    quantity = models.PositiveIntegerField(default=1) # Cantidad de productos en el pedido

    def __str__(self):
        return f"Producto: {self.product.name} - Cantidad: {self.quantity}"