from django.db import models
from django.contrib.auth.models import AbstractUser


# -------------------- USER MODEL --------------------
class User(AbstractUser):
    ROLE_CHOICES = [
        ('Admin', 'Admin'),
        ('Employee', 'Employee'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='Employee')
    department = models.CharField(max_length=100, blank=True)
    credit_limit = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    is_active = models.BooleanField(default=True)  # ✅ Added for soft delete

    def soft_delete(self):
        """Mark user as inactive instead of deleting."""
        self.is_active = False
        self.save()

    def __str__(self):
        return self.username


# -------------------- CATEGORY MODEL --------------------
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    is_active = models.BooleanField(default=True)  # ✅ Added

    def soft_delete(self):
        self.is_active = False
        self.save()

    def __str__(self):
        return self.name


# -------------------- PRODUCT MODEL --------------------
class Product(models.Model):
    PURCHASE_CHOICES = [
        ('Direct', 'Direct'),
        ('Savings+Credit', 'Savings+Credit'),
        ('FullCredit', 'FullCredit'),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    stock_quantity = models.PositiveIntegerField(default=0)
    image_url = models.URLField(blank=True)
    purchase_option = models.CharField(max_length=20, choices=PURCHASE_CHOICES, default='Direct')
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)  # ✅ Added

    def soft_delete(self):
        self.is_active = False
        self.save()

    def __str__(self):
        return self.name


# -------------------- ORDER MODEL --------------------
class Order(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Completed', 'Completed'),
        ('Rejected', 'Rejected'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)  # ✅ Added

    def soft_delete(self):
        self.is_active = False
        self.save()

    def __str__(self):
        return f"Order #{self.id} by {self.user.username}"


# -------------------- PAYMENT MODEL --------------------
class Payment(models.Model):
    METHOD_CHOICES = [
        ('Direct', 'Direct'),
        ('Credit', 'Credit'),
        ('Savings', 'Savings'),
    ]

    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=METHOD_CHOICES)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for Order #{self.order.id}"


# -------------------- PRODUCT SAVINGS MODEL --------------------
class ProductSavings(models.Model):
    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Completed', 'Completed'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    target_amount = models.DecimalField(max_digits=10, decimal_places=2)
    saved_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Active')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Savings {self.user.username} - {self.product.name}"


# -------------------- SAVINGS TRANSACTION MODEL --------------------
class SavingsTransaction(models.Model):
    TRANSACTION_TYPES = [
        ('Deposit', 'Deposit'),
        ('Withdraw', 'Withdraw'),
    ]

    savings = models.ForeignKey(ProductSavings, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_TYPES)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.transaction_type} - {self.amount}"


# -------------------- CREDIT TRANSACTION MODEL --------------------
class CreditTransaction(models.Model):
    TRANSACTION_TYPES = [
        ('CreditUsed', 'CreditUsed'),
        ('CreditRepaid', 'CreditRepaid'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPES)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.transaction_type} - {self.amount} ({self.user.username})"


# -------------------- AUDIT LOG MODEL --------------------
class AuditLog(models.Model):
    ACTION_TYPES = [
        ('Create', 'Create'),
        ('Update', 'Update'),
        ('Delete', 'Delete'),
        ('Login', 'Login'),
        ('Logout', 'Logout'),
        ('Payment', 'Payment'),
    ]

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    action_type = models.CharField(max_length=20, choices=ACTION_TYPES)
    description = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    def __str__(self):
        username = self.user.username if self.user else "System"
        return f"{self.action_type} by {username} at {self.timestamp}"


# -------------------- NOTIFICATION MODEL --------------------
class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Notification for {self.user.username} - {'Read' if self.is_read else 'Unread'}"


# -------------------- SYSTEM SETTINGS MODEL --------------------
class SystemSetting(models.Model):
    key = models.CharField(max_length=100, unique=True)
    value = models.CharField(max_length=500)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.key}: {self.value}"


# -------------------- FEEDBACK MODEL --------------------
class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Feedback from {self.user.username} - {self.subject}"
