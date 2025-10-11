from rest_framework import serializers
from .models import (
    User, Category, Product, Order, Payment,
    ProductSavings, SavingsTransaction, CreditTransaction,
    AuditLog, Notification, SystemSetting, Feedback
)


# -------------------- USER SERIALIZER --------------------
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role', 'department', 'credit_limit']


# -------------------- CATEGORY SERIALIZER --------------------
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']


# -------------------- PRODUCT SERIALIZER --------------------
class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'description', 'price', 'category', 'category_name',
            'stock_quantity', 'image_url', 'purchase_option', 'created_at'
        ]


# -------------------- ORDER SERIALIZER --------------------
class OrderSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    user_name = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Order
        fields = [
            'id', 'user', 'user_name', 'product', 'product_name',
            'quantity', 'total_amount', 'status', 'created_at'
        ]


# -------------------- PAYMENT SERIALIZER --------------------
class PaymentSerializer(serializers.ModelSerializer):
    order_detail = OrderSerializer(source='order', read_only=True)

    class Meta:
        model = Payment
        fields = ['id', 'order', 'order_detail', 'amount', 'payment_method', 'timestamp']


# -------------------- PRODUCT SAVINGS SERIALIZER --------------------
class ProductSavingsSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.username', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)

    class Meta:
        model = ProductSavings
        fields = [
            'id', 'user', 'user_name', 'product', 'product_name',
            'target_amount', 'saved_amount', 'status', 'created_at'
        ]


# -------------------- SAVINGS TRANSACTION SERIALIZER --------------------
class SavingsTransactionSerializer(serializers.ModelSerializer):
    savings_detail = ProductSavingsSerializer(source='savings', read_only=True)

    class Meta:
        model = SavingsTransaction
        fields = ['id', 'savings', 'savings_detail', 'amount', 'transaction_type', 'timestamp']


# -------------------- CREDIT TRANSACTION SERIALIZER --------------------
class CreditTransactionSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = CreditTransaction
        fields = ['id', 'user', 'user_name', 'amount', 'transaction_type', 'timestamp']


# -------------------- AUDIT LOG SERIALIZER --------------------
class AuditLogSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = AuditLog
        fields = ['id', 'user', 'user_name', 'action_type', 'description', 'timestamp', 'ip_address']


# -------------------- NOTIFICATION SERIALIZER --------------------
class NotificationSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Notification
        fields = ['id', 'user', 'user_name', 'message', 'is_read', 'created_at']


# -------------------- SYSTEM SETTINGS SERIALIZER --------------------
class SystemSettingSerializer(serializers.ModelSerializer):
    class Meta:
        model = SystemSetting
        fields = ['id', 'key', 'value', 'description']


# -------------------- FEEDBACK SERIALIZER --------------------
class FeedbackSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Feedback
        fields = ['id', 'user', 'user_name', 'subject', 'message', 'created_at']
