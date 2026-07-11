from django.urls import path
from .views import WishlistView, WishlistItemView

urlpatterns = [
    path('', WishlistView.as_view(), name='wishlist'),
    path('items', WishlistItemView.as_view(), name='wishlist-item-add'),
    path('items/<int:item_id>', WishlistItemView.as_view(), name='wishlist-item-remove'),
]