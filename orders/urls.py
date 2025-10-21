from django.urls import path
from .views import OrderView

urlpatterns = [
    path('orden/', OrderView.as_view(), name='order')
]
