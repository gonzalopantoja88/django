from django.views.generic import DetailView

from .models import Order

class OrderView(DetailView):
    model = Order
    template_name = 'order_detail.html'
    context_object_name = 'order' # Nombre del contexto que se usara en el template para mostrar la orden activa.

    def get_object(self, queryset=None):
        return Order.objects.filter(is_active=True)
