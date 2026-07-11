from django.urls import path
from .user_views import ProfileView, AddressListCreateView, AddressDetailView

urlpatterns = [
    path('me', ProfileView.as_view(), name='user-profile'),
    path('me/addresses', AddressListCreateView.as_view(), name='address-list'),
    path('me/addresses/<int:pk>', AddressDetailView.as_view(), name='address-detail'),
]