from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import WishlistItem
from .serializers import WishlistItemSerializer


class WishlistView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        items = WishlistItem.objects.filter(user=request.user).select_related('product')
        return Response(WishlistItemSerializer(items, many=True).data)


class WishlistItemView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        product_id = request.data.get('product_id')
        item, _ = WishlistItem.objects.get_or_create(
            user=request.user, product_id=product_id
        )
        return Response(WishlistItemSerializer(item).data, status=status.HTTP_201_CREATED)

    def delete(self, request, item_id):
        WishlistItem.objects.filter(user=request.user, id=item_id).delete()
        return Response({'detail': 'Removed from wishlist.'})