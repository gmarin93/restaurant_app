from django.db import models
from .Order import Order
from .MenuItem import MenuItem

# Create your models here.

class OrderItemStatus(models.TextChoices):
    PENDING = 'pending'
    PROCESSING = 'processing'
    COMPLETED = 'completed'
    CANCELLED = 'cancelled'
    REFUNDED = 'refunded'
    FAILED = 'failed'

class OrderItem(models.Model):
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    status = models.CharField(max_length=100, choices=OrderItemStatus.choices)
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Order Items"
        ordering = ['order', 'menu_item']
    
    def __str__(self):
        return f"{self.order.name} - {self.menu_item.name}"
    
    def set_status(self, status):
        self.status = status
        self.save()
    
    def set_notes(self, notes):
        self.notes = notes
        self.save()
    
    def set_quantity(self, quantity):   
        self.quantity = quantity
        self.save()
    
    def set_price(self, price):
        self.price = price
        self.save()