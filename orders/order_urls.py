from django.urls import path
from .order_views import OrderListCreateView, OrderDetailView, OrderStatusView

urlpatterns = [
    path('', OrderListCreateView.as_view(), name='order-list'),
    path('<int:pk>', OrderDetailView.as_view(), name='order-detail'),
    path('<int:pk>/status', OrderStatusView.as_view(), name='order-status'),
]