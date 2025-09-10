from django.db import models

# Create your models here.

class TableStatus(models.TextChoices):
    AVAILABLE = 'available'
    OCCUPIED = 'occupied'
    MAINTENANCE = 'maintenance'

class Table(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    capacity = models.IntegerField()
    status = models.CharField(max_length=100, choices=TableStatus.choices)
    location = models.CharField(max_length=100)
    is_reserved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Tables"
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def set_status(self, status):
        self.status = status
        self.save()
    
    def set_location(self, location):
        self.location = location
        self.save()
        
    def set_capacity(self, capacity):
        self.capacity = capacity
        self.save()
        
    def set_is_reserved(self, is_reserved):
        self.is_reserved = is_reserved
        self.save()

    def get_table_status(self):
        return self.status
    
    def get_table_location(self):
        return self.location
    
    def get_table_capacity(self):
        return self.capacity
    