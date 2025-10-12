from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import (
    User, Category, Product, Order, Payment,
    ProductSavings, SavingsTransaction, CreditTransaction,
    AuditLog, Notification, SystemSetting, Feedback
)

# -------------------- CUSTOM USER ADMIN --------------------
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    fieldsets = (
        (None, {'fields': ('username', 'email', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'department')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions', 'role')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'role', 'department', 'credit_limit', 'is_staff', 'is_superuser'),
        }),
    )
    list_display = ('username', 'email', 'role', 'is_staff', 'is_superuser', 'is_active')
    search_fields = ('username', 'email')
    ordering = ('username',)

# -------------------- CATEGORY ADMIN --------------------
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

# -------------------- PRODUCT ADMIN --------------------
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'stock_quantity', 'purchase_option', 'is_active', 'created_at')
    list_filter = ('category', 'purchase_option', 'is_active')
    search_fields = ('name', 'description')

# -------------------- ORDER ADMIN --------------------
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'product', 'quantity', 'total_amount', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('user__username', 'product__name')

# -------------------- PAYMENT ADMIN --------------------
@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'amount', 'payment_method', 'timestamp')
    list_filter = ('payment_method',)
    search_fields = ('order__id', 'order__user__username')

# -------------------- PRODUCT SAVINGS ADMIN --------------------
@admin.register(ProductSavings)
class ProductSavingsAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'target_amount', 'saved_amount', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('user__username', 'product__name')

# -------------------- SAVINGS TRANSACTION ADMIN --------------------
@admin.register(SavingsTransaction)
class SavingsTransactionAdmin(admin.ModelAdmin):
    list_display = ('savings', 'amount', 'transaction_type', 'timestamp')
    list_filter = ('transaction_type',)
    search_fields = ('savings__user__username', 'savings__product__name')

# -------------------- CREDIT TRANSACTION ADMIN --------------------
@admin.register(CreditTransaction)
class CreditTransactionAdmin(admin.ModelAdmin):
    list_display = ('user', 'amount', 'transaction_type', 'timestamp')
    list_filter = ('transaction_type',)
    search_fields = ('user__username',)

# -------------------- AUDIT LOG ADMIN --------------------
@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'action_type', 'description', 'timestamp', 'ip_address')
    list_filter = ('action_type',)
    search_fields = ('user__username', 'description')

# -------------------- NOTIFICATION ADMIN --------------------
@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('user', 'message', 'is_read', 'created_at')
    list_filter = ('is_read',)
    search_fields = ('user__username', 'message')

# -------------------- SYSTEM SETTINGS ADMIN --------------------
@admin.register(SystemSetting)
class SystemSettingAdmin(admin.ModelAdmin):
    list_display = ('key', 'value', 'description')
    search_fields = ('key',)

# -------------------- FEEDBACK ADMIN --------------------
@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('user', 'subject', 'message', 'created_at')
    search_fields = ('user__username', 'subject', 'message')
