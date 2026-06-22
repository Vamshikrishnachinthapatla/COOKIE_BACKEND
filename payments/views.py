import hmac
import hashlib
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.conf import settings
from orders.models import Order
from .models import Payment


class CreatePaymentView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, order_id):
        try:
            order = Order.objects.get(id=order_id, user=request.user)
        except Order.DoesNotExist:
            return Response({'detail': 'Order not found.'}, status=status.HTTP_404_NOT_FOUND)

        try:
            import razorpay
            client = razorpay.Client(
                auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
            )
            amount_paise = int(order.total * 100)
            razorpay_order = client.order.create({
                'amount': amount_paise,
                'currency': 'INR',
                'receipt': order.order_number,
            })

            payment, _ = Payment.objects.get_or_create(
                order=order,
                defaults={'amount': order.total}
            )
            payment.razorpay_order_id = razorpay_order['id']
            payment.save()

            return Response({
                'razorpay_order_id': razorpay_order['id'],
                'amount': amount_paise,
                'currency': 'INR',
                'order_number': order.order_number,
                'key': settings.RAZORPAY_KEY_ID,
            })

        except ImportError:
            return Response(
                {'detail': 'Run: pip install razorpay'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )


class VerifyPaymentView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        razorpay_order_id = request.data.get('razorpay_order_id')
        razorpay_payment_id = request.data.get('razorpay_payment_id')
        razorpay_signature = request.data.get('razorpay_signature')

        try:
            payment = Payment.objects.get(razorpay_order_id=razorpay_order_id)
        except Payment.DoesNotExist:
            return Response({'detail': 'Payment not found.'}, status=status.HTTP_404_NOT_FOUND)

        key_secret = getattr(settings, 'RAZORPAY_KEY_SECRET', '').encode()
        msg = f"{razorpay_order_id}|{razorpay_payment_id}".encode()
        expected = hmac.new(key_secret, msg, hashlib.sha256).hexdigest()

        if hmac.compare_digest(expected, razorpay_signature):
            payment.razorpay_payment_id = razorpay_payment_id
            payment.razorpay_signature = razorpay_signature
            payment.status = 'success'
            payment.save()
            payment.order.status = 'confirmed'
            payment.order.save()
            return Response({'detail': 'Payment verified.', 'status': 'success'})
        else:
            payment.status = 'failed'
            payment.save()
            return Response({'detail': 'Invalid signature.'}, status=status.HTTP_400_BAD_REQUEST)