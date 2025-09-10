from rest_framework import viewsets
from ..models import Order
from ..serializers import OrderSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    
    def get_customer_table(self, request):
        order = self.get_object()
        return Response(order.get_customer_table())
    
    def set_order_table(self, request):
        order = self.get_object()
        table = request.data.get('table')
        order.set_table(table)
        order.save()
        return Response(order.get_customer_table())
    
    def set_order_payment_method(self, request):
        order = self.get_object()
        payment_method = request.data.get('payment_method')
        order.set_payment_method(payment_method)
        order.save()
        return Response(order.get_customer_table())
    
    def set_order_payment_status(self, request):
        order = self.get_object()
        payment_status = request.data.get('payment_status')
        order.set_payment_status(payment_status)
        order.save()
        return Response(order.get_customer_table())
    
    def set_order_customer(self, request):
        order = self.get_object()
        customer = request.data.get('customer')
        order.set_customer(customer)
        order.save()
        return Response(order.get_customer_table())
    
    def set_order_staff(self, request):
        order = self.get_object()
        staff = request.data.get('staff')
        order.set_staff(staff)
        order.save()
        return Response(order.get_customer_table())