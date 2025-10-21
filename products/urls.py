from django.urls import path
from .views import ProductFromView, ProductListView

urlpatterns = [
    path('', ProductListView.as_view(), name='listar_productos'),
    path('agregar/', ProductFromView.as_view(), name='agregar_producto')
]
