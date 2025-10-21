from django.urls import reverse_lazy
from django.views import generic

from .models import Product
from .forms import ProductForm

class ProductFromView(generic.FormView):
    template_name = 'product_form.html'
    form_class = ProductForm
    success_url = reverse_lazy('agregar_producto') # Redirigir a la misma pagina despues de agregar el producto con el formulario.

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)
    

class ProductListView(generic.ListView):
    model = Product
    template_name = 'product_list.html'
    context_object_name = 'products' # Nombre del contexto que se usara en el template para listar los productos.

    def get_queryset(self):
        from .models import Product
        return Product.objects.all()