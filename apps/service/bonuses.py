from apps.models import Client
from django.db.models import F

def add_bonus_to_all_clients():
    Client.objects.update(balance=F('balance') + 1000)
