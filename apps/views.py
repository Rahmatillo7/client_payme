from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from apps.models import Client
from apps.service.json_handlers import add_payment_from_json
from apps.service.bonuses import add_bonus_to_all_clients
from apps.utils.debug import get_negative_balance_clients
from apps.service.payments import add_payment  # agar alohida payment function ishlatsa

# Swagger schema for payment
payment_param = openapi.Schema(
    type=openapi.TYPE_OBJECT,
    properties={
        'client_id': openapi.Schema(type=openapi.TYPE_INTEGER, description="ID of the client"),
        'amount': openapi.Schema(type=openapi.TYPE_NUMBER, description="Payment amount")
    },
    required=['client_id', 'amount']
)

# -----------------------------
# ADD PAYMENT
# -----------------------------
class AddPaymentAPIView(APIView):
    @swagger_auto_schema(request_body=payment_param)
    def post(self, request):
        try:
            result = add_payment_from_json(request.data)
            return Response({
                "status": "success",
                "payment": result
            }, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(operation_description="Get all clients and their balances")
    def get(self, request):
        clients = Client.objects.all().values("id", "full_name", "balance")
        return Response({
            "count": clients.count(),
            "clients": list(clients)
        })
# -----------------------------
# ADD BONUS
# -----------------------------
class AddBonusAPIView(APIView):
    @swagger_auto_schema(operation_description="Add 1000 bonus to all clients")
    def post(self, request):
        add_bonus_to_all_clients()
        # Yangilangan balans bilan qaytarish
        clients = Client.objects.all().values("id", "full_name", "balance")
        return Response({
            "status": "bonus added",
            "clients": list(clients)
        })

    @swagger_auto_schema(operation_description="Test GET info for Add Bonus")
    def get(self, request):
        clients = Client.objects.all().values("id", "full_name", "balance")
        return Response({
            "count": clients.count(),
            "clients": list(clients)
        })


# -----------------------------
# NEGATIVE BALANCE CLIENTS
# -----------------------------
class NegativeBalanceClientsAPIView(APIView):
    @swagger_auto_schema(operation_description="Get all clients with negative balance via GET")
    def get(self, request):
        # GET orqali manfiy clientlar
        clients = Client.objects.filter(balance__lt=0)
        data = [
            {"id": c.id, "full_name": c.full_name, "balance": float(c.balance)}
            for c in clients
        ]
        return Response({
            "count": len(data),
            "negative_clients": data
        })

    # Bu yerga POST methodni qo'shamiz
    @swagger_auto_schema(
        operation_description="Get clients with negative balance via POST",
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                'min_balance': openapi.Schema(
                    type=openapi.TYPE_NUMBER,
                    description="Minimum balance to filter"
                ),
            }
        )
    )
    def post(self, request):
        # POST orqali min_balance parametrini olish
        min_balance = request.data.get('min_balance', 0)
        clients = Client.objects.filter(balance__lt=min_balance)
        data = [
            {"id": c.id, "full_name": c.full_name, "balance": float(c.balance)}
            for c in clients
        ]
        return Response({
            "count": len(data),
            "negative_clients": data
        })