from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.decorators import action

from .models import (
    User, Category, Product, Order, Payment,
    ProductSavings, SavingsTransaction, CreditTransaction,
    AuditLog, Notification, SystemSetting, Feedback
)
from .serializers import (
    UserSerializer, CategorySerializer, ProductSerializer, OrderSerializer,
    PaymentSerializer, ProductSavingsSerializer, SavingsTransactionSerializer,
    CreditTransactionSerializer, AuditLogSerializer, NotificationSerializer,
    SystemSettingSerializer, FeedbackSerializer
)


# -------------------- USER VIEWSET --------------------
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]


# -------------------- CATEGORY VIEWSET --------------------
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]


# -------------------- PRODUCT VIEWSET --------------------
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]


# -------------------- ORDER VIEWSET --------------------
class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        order = serializer.save(user=self.request.user)
        # Automatically log order creation
        AuditLog.objects.create(
            user=self.request.user,
            action_type='Create',
            description=f"Created order #{order.id} for product {order.product.name}"
        )


# -------------------- PAYMENT VIEWSET --------------------
class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        payment = serializer.save()
        AuditLog.objects.create(
            user=payment.order.user,
            action_type='Payment',
            description=f"Payment of {payment.amount} for Order #{payment.order.id}"
        )


# -------------------- PRODUCT SAVINGS VIEWSET --------------------
class ProductSavingsViewSet(viewsets.ModelViewSet):
    queryset = ProductSavings.objects.all()
    serializer_class = ProductSavingsSerializer
    permission_classes = [IsAuthenticated]


# -------------------- SAVINGS TRANSACTION VIEWSET --------------------
class SavingsTransactionViewSet(viewsets.ModelViewSet):
    queryset = SavingsTransaction.objects.all()
    serializer_class = SavingsTransactionSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        transaction = serializer.save()
        savings = transaction.savings

        # Update saved amount
        if transaction.transaction_type == 'Deposit':
            savings.saved_amount += transaction.amount
        elif transaction.transaction_type == 'Withdraw':
            savings.saved_amount -= transaction.amount
        savings.save()

        # Mark savings as completed if target reached
        if savings.saved_amount >= savings.target_amount:
            savings.status = 'Completed'
            savings.save()


# -------------------- CREDIT TRANSACTION VIEWSET --------------------
class CreditTransactionViewSet(viewsets.ModelViewSet):
    queryset = CreditTransaction.objects.all()
    serializer_class = CreditTransactionSerializer
    permission_classes = [IsAuthenticated]


# -------------------- AUDIT LOG VIEWSET --------------------
class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AuditLog.objects.all().order_by('-timestamp')
    serializer_class = AuditLogSerializer
    permission_classes = [IsAuthenticated]


# -------------------- NOTIFICATION VIEWSET --------------------
class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=True, methods=['post'])
    def mark_as_read(self, request, pk=None):
        notification = self.get_object()
        notification.is_read = True
        notification.save()
        return Response({'message': 'Notification marked as read'})


# -------------------- SYSTEM SETTINGS VIEWSET --------------------
class SystemSettingViewSet(viewsets.ModelViewSet):
    queryset = SystemSetting.objects.all()
    serializer_class = SystemSettingSerializer
    permission_classes = [IsAuthenticated]


# -------------------- FEEDBACK VIEWSET --------------------
class FeedbackViewSet(viewsets.ModelViewSet):
    queryset = Feedback.objects.all()
    serializer_class = FeedbackSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        feedback = serializer.save(user=self.request.user)
        AuditLog.objects.create(
            user=self.request.user,
            action_type='Create',
            description=f"Submitted feedback: {feedback.subject}"
        )
