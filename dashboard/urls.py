from django.urls import path
from .views import SummaryView, SalesView, CustomersView

urlpatterns = [
    path('summary', SummaryView.as_view(), name='dashboard-summary'),
    path('sales', SalesView.as_view(), name='dashboard-sales'),
    path('customers', CustomersView.as_view(), name='dashboard-customers'),
]