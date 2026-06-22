from django.urls import path
from .views import CategoryListView, ProductListView, ProductDetailView, ReviewCreateView

urlpatterns = [
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('', ProductListView.as_view(), name='product-list'),
    path('<slug:slug>/', ProductDetailView.as_view(), name='product-detail'),
    path('<slug:slug>/reviews/', ReviewCreateView.as_view(), name='product-review'),
]