from django import forms
from .models import Product


class ProductForm(forms.Form):
    name = forms.CharField(max_length=100, label="Nombre")
    description = forms.CharField(max_length=255, label="Descripción", widget=forms.Textarea)
    price = forms.DecimalField(max_digits=10, decimal_places=2, label="Precio")
    available = forms.BooleanField(required=False, initial=True, label="Disponible")
    photo = forms.ImageField(required=False, label="Foto")

    def save(self):
        data = self.cleaned_data
        product = Product(
            name=data['name'],
            description=data['description'],
            price=data['price'],
            available=data['available'],
            photo=data.get('photo')
        )
        product.save()
        return product