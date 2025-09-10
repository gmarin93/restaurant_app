from rest_framework import viewsets
from ..models import Table
from ..serializers import TableSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

class TableViewSet(viewsets.ModelViewSet):
    queryset = Table.objects.all()
    serializer_class = TableSerializer
    
    def get_table_status(self, request):
        table = self.get_object()
        return Response(table.get_table_status())
    
    def get_table_location(self, request):
        table = self.get_object()
        return Response(table.get_table_location())
    
    def get_table_capacity(self, request):      
        table = self.get_object()
        return Response(table.get_table_capacity())
    
    def get_table_is_reserved(self, request):
        table = self.get_object()
        return Response(table.get_table_is_reserved())
    
    def set_table_status(self, request):
        table = self.get_object()
        status = request.data.get('status')
        table.set_status(status)
        table.save()
        return Response(table.get_table_status())
    
    def set_table_location(self, request):
        table = self.get_object()
        location = request.data.get('location')
        table.set_location(location)
        table.save()
        return Response(table.get_table_location())
    
    def set_table_capacity(self, request):  
        table = self.get_object()
        capacity = request.data.get('capacity')
        table.set_capacity(capacity)
        table.save()
        return Response(table.get_table_capacity())
    
    def set_table_is_reserved(self, request):
        table = self.get_object()
        is_reserved = request.data.get('is_reserved')
        table.set_is_reserved(is_reserved)
        table.save()
        return Response(table.get_table_is_reserved())