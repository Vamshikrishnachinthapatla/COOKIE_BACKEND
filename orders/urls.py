from django.urls import path
from .views import (CartView, CartItemView, ClearCartView,
                    PlaceOrderView, OrderListView, OrderDetailView)

urlpatterns = [
    path('cart/', CartView.as_view(), name='cart'),
    path('cart/items/', CartItemView.as_view(), name='cart-item-add'),
    path('cart/items/<int:item_id>/', CartItemView.as_view(), name='cart-item-update'),
    path('cart/clear/', ClearCartView.as_view(), name='cart-clear'),
    path('', OrderListView.as_view(), name='order-list'),
    path('place/', PlaceOrderView.as_view(), name='place-order'),
    path('<int:pk>/', OrderDetailView.as_view(), name='order-detail'),
]