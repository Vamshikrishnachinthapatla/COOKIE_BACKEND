from django.shortcuts import render

# Create your views here.
from rest_framework import permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from orders.models import Order
from products.models import Product
from django.contrib.auth import get_user_model

User = get_user_model()


class SummaryView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        orders = Order.objects.all()
        revenue = sum(o.total for o in orders)
        return Response({
            'revenue': float(revenue),
            'ordersCount': orders.count(),
            'usersCount': User.objects.count(),
            'pendingOrders': orders.filter(status='pending').count(),
            'productsCount': Product.objects.count(),
        })


class SalesView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        from django.db.models import Sum, Count
        from django.db.models.functions import TruncDate
        sales = (Order.objects
                 .values(date=TruncDate('created_at'))
                 .annotate(revenue=Sum('total'), count=Count('id'))
                 .order_by('date'))
        return Response(list(sales))


class CustomersView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        users = User.objects.all().values(
            'id', 'email', 'first_name', 'last_name', 'phone', 'created_at'
        )
        return Response(list(users))