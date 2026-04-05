from django.urls import path
from .views import CartView, UpdateCartView, RemoveFromCartView

urlpatterns = [
    path('', CartView.as_view(), name='cart-view'),
    path('update/', UpdateCartView.as_view(), name='update-cart'),
    path('remove/<int:product_id>/', RemoveFromCartView.as_view(), name='remove-from-cart'),
]
