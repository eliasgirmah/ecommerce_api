from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser
from rest_framework.decorators import action

from rest_framework.permissions import IsAdminUser
from .models import User
from .serializers import UserSerializer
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


from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import viewsets
from .models import ProductSavings
from .serializers import ProductSavingsSerializer, UserSerializer


# -------------------- USER VIEWSET --------------------
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.filter(is_active=True)
    serializer_class = UserSerializer
    permission_classes = [IsAdminUser]  # Only admin can list, create, update, delete users

    def get_permissions(self):
        if self.action == 'create':  # Registration
            return [IsAdminUser()]
        elif self.action in ['list', 'retrieve', 'update', 'partial_update', 'destroy']:
            return [IsAdminUser()]  # Admin-only access
        return [IsAuthenticated()]


# -------------------- CATEGORY VIEWSET --------------------
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]


# -------------------- PRODUCT VIEWSET --------------------
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return ProductSavings.objects.filter(user=self.request.user)
    # Soft-delete instead of hard delete
    def destroy(self, request, *args, **kwargs):
        product = self.get_object()
        product.is_active = False
        product.save()
        return Response({"message": "Product deactivated (soft-delete)."})
 

from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Order, ProductSavings, AuditLog
from .serializers import OrderSerializer

# -------------------- ORDER VIEWSET --------------------
class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.filter(is_active=True, product__is_active=True, user__is_active=True)
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        product = serializer.validated_data['product']
        quantity = serializer.validated_data.get('quantity', 1)
        total_amount = product.price * quantity
        payment_method = request.data.get('payment_method', 'Direct')
        user = request.user

        # Savings+Credit validation
        if payment_method == 'Savings+Credit':
            try:
                savings = ProductSavings.objects.get(user=user, product=product)
            except ProductSavings.DoesNotExist:
                return Response(
                    {"error": "You have no savings plan for this product."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            if savings.saved_amount < 0.25 * product.price:
                return Response(
                    {"error": "You must save at least 25% before using credit."},
                    status=status.HTTP_400_BAD_REQUEST
                )

        # Save order
        order = serializer.save(user=user, total_amount=total_amount)

        # Audit log
        AuditLog.objects.create(
            user=user,
            action_type='Create',
            description=f"Created order #{order.id} for product {product.name}"
        )

        headers = self.get_success_headers(serializer.data)
        return Response(
            {"message": "Order placed successfully!", "order_id": order.id},
            status=status.HTTP_201_CREATED,
            headers=headers
        )

    def destroy(self, request, *args, **kwargs):
        order = self.get_object()
        # Soft-delete: mark inactive instead of deleting
        order.is_active = False
        order.save()
        return Response({"message": "Order deactivated (soft-delete)."}, status=status.HTTP_200_OK)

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
    queryset = ProductSavings.objects.filter(user__is_active=True, product__is_active=True)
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
    queryset = CreditTransaction.objects.filter(user__is_active=True)
    serializer_class = CreditTransactionSerializer
    permission_classes = [IsAuthenticated]


# -------------------- AUDIT LOG VIEWSET --------------------
class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AuditLog.objects.all().order_by('-timestamp')
    serializer_class = AuditLogSerializer
    permission_classes = [IsAuthenticated]


# -------------------- NOTIFICATION VIEWSET --------------------
class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.filter(user__is_active=True)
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
    queryset = Feedback.objects.filter(user__is_active=True)
    serializer_class = FeedbackSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        feedback = serializer.save(user=self.request.user)
        AuditLog.objects.create(
            user=self.request.user,
            action_type='Create',
            description=f"Submitted feedback: {feedback.subject}"
        )
# In views.py
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile_view(request):
    serializer = UserSerializer(request.user)
    return Response(serializer.data)
