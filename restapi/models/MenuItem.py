from django.db import models
from .Category import Category

# Create your models here.

class MenuItem(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='menu_items/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Menu Items"
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def set_name(self, name):
        self.name = name
        self.save()
    
    def set_description(self, description):
        self.description = description
        self.save()