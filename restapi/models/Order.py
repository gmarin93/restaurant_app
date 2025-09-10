from django.db import models
from .User import User
from .Table import Table
# Create your models here.

class OrderStatus(models.TextChoices):
    PENDING = 'pending'
    PROCESSING = 'processing'
    COMPLETED = 'completed'
    CANCELLED = 'cancelled'
    REFUNDED = 'refunded'
    FAILED = 'failed'

class PaymentMethod(models.TextChoices):
    CASH = 'cash'
    CREDIT_CARD = 'credit_card'
    DEBIT_CARD = 'debit_card'
    PAYPAL = 'paypal'

class PaymentStatus(models.TextChoices):
    PENDING = 'pending'
    COMPLETED = 'completed'
    FAILED = 'failed'

class Order(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=100, choices=OrderStatus.choices)
    customer = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    staff = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    table = models.ForeignKey(Table, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=100, choices=PaymentMethod.choices)
    payment_status = models.CharField(max_length=100, choices=PaymentStatus.choices)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Orders"
        ordering = ['customer', 'staff', 'table', 'name']
    
    def __str__(self):
        return self.name
    
    def set_status(self, status):
        self.status = status
        self.save()
    
    def set_total_price(self, total_price):
        self.total_price = total_price
        self.save()
        
    def set_payment_method(self, payment_method):
        self.payment_method = payment_method
        self.save()
        
    def set_payment_status(self, payment_status):
        self.payment_status = payment_status
        self.save()
        
    def set_customer(self, customer):
        self.customer = customer
        self.save()
        
    def set_staff(self, staff):
        self.staff = staff
        self.save()
        
    def set_table(self, table):
        self.table = table
        self.save()
        
    def get_customer(self):
        return self.customer.name
    
    def get_staff(self):
        return self.staff.name
    
    def get_table(self):
        return self.table.name
    
    def get_customer_table(self):
        return self.customer.name + " - " + self.table.name
        