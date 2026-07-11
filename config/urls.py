from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('users.urls')),
    path('api/products/', include('products.urls')),
    path('api/cart/', include('orders.cart_urls')),
    path('api/orders/', include('orders.order_urls')),
    path('api/payments/', include('payments.urls')),
    path('api/users/', include('users.user_urls')),
    path('api/wishlist/', include('wishlist.urls')),
    path('api/reviews/', include('products.review_urls')),
    path('api/dashboard/', include('dashboard.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)