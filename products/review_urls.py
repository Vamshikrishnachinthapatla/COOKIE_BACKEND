from django.urls import path
from .review_views import ReviewListCreateView, ReviewDetailView

urlpatterns = [
    path('', ReviewListCreateView.as_view(), name='review-list'),
    path('<int:pk>', ReviewDetailView.as_view(), name='review-detail'),
]