from django.db import models

# Create your models here.


class UserRole(models.TextChoices):
    ADMIN = 'admin'
    USER = 'user'
    STAFF = 'staff'
class UserStatus(models.TextChoices):
    ACTIVE = 'active'
    INACTIVE = 'inactive'
    PENDING = 'pending'

class UserType(models.TextChoices):
    CUSTOMER = 'customer'
    STAFF = 'staff'
    ADMIN = 'admin'


class User(models.Model):
    name = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=100, choices=UserRole.choices)
    status = models.CharField(max_length=100, choices=UserStatus.choices)
    type = models.CharField(max_length=100, choices=UserType.choices)       
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name_plural = "Users"
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def set_status(self, status):
        self.status = status
        self.save()