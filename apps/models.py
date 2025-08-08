from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.conf import settings
from datetime import datetime
from django.contrib.auth import get_user_model
from services.utils import generate_random_string
# import timezone


class UserManager(BaseUserManager):
    def create_user(self, number_phone, pin=None, **extra_fields):
        if not number_phone:
            raise ValueError("The phone number must be set")
        if not pin or len(str(pin)) < 6:
            raise ValueError("PIN must be exactly 6 digits")

        user = self.model(number_phone=number_phone, **extra_fields)
        user.set_password(pin)
        user.save(using=self._db)
        return user

    def create_superuser(self, number_phone, pin=None, **extra_fields):
        print(pin, type(pin))
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', 'staff_officer')  # default role untuk superuser
        return self.create_user(number_phone, pin, **extra_fields)


class Users(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = (
        ('merchant', 'Merchant'),
        ('customer', 'Customer'),
        ('staff_officer', 'Staff Officer'),
    )

    id = models.AutoField(primary_key=True)
    number_phone = models.CharField(max_length=14, unique=True)
    pin = models.CharField(max_length=6, null=False)  # bisa disimpan sebagai password hash
    name = models.CharField(max_length=6, null=True, default=generate_random_string())

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='customer')
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    # Opsional untuk OTP di masa depan
    otp_code = models.CharField(max_length=6, null=True, blank=True)
    otp_expired = models.DateTimeField(null=True, blank=True)

    USERNAME_FIELD = 'number_phone'
    REQUIRED_FIELDS = ['pin']  # PIN tidak dimasukkan karena kita set lewat `set_password`

    objects = UserManager()

    def __str__(self):
        return self.number_phone


class Category(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, null=False, default='')
    owner = models.ForeignKey(Users, on_delete=models.SET_NULL, null=True, related_name='categories')  # merchant yang punya kategori

    def __str__(self):
        return self.name


class Product(models.Model):
    id = models.AutoField(primary_key=True)
    owner = models.ForeignKey(Users, on_delete=models.SET_NULL, null=True, related_name='products')  # merchant
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='products')
    name = models.CharField(max_length=200, null=False, default='')
    description = models.TextField()
    price = models.PositiveIntegerField()
    stock = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class ProductAttributeType(models.Model):
    id = models.AutoField(primary_key=True)
    owner = models.ForeignKey(Users, on_delete=models.SET_NULL, null=True, related_name='attribute_types')
    name = models.CharField(max_length=20, null=False, default='')  # Contoh: warna, ukuran

    def __str__(self):
        return f"{self.name} (by {self.owner.username})"


class ProductAttributeValue(models.Model):
    attribute_type = models.ForeignKey(ProductAttributeType, on_delete=models.SET_NULL, null=True, related_name='values')
    value = models.CharField(max_length=25, null= False)  # Contoh: Merah, Biru, L, XL

    def __str__(self):
        return f"{self.value} ({self.attribute_type.name})"
    

class ProductAttributeAssignment(models.Model):
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, related_name='attribute_assignments')
    attribute_type = models.ForeignKey(ProductAttributeType, on_delete=models.SET_NULL, null=True)
    value = models.ForeignKey(ProductAttributeValue, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"{self.product.name} - {self.attribute_type.name}: {self.value.value}"


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, related_name='images')
    public_url = models.URLField()
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Gambar untuk {self.product.name}"
