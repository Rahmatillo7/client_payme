from django.urls import path
from apps.views import AddPaymentAPIView, AddBonusAPIView, NegativeBalanceClientsAPIView

urlpatterns = [
    path('api/add-payment/', AddPaymentAPIView.as_view(), name='add-payment'),
    path('api/add-bonus/', AddBonusAPIView.as_view(), name='add-bonus'),
    path('api/negative-clients/', NegativeBalanceClientsAPIView.as_view(), name='negative-clients'),
]
