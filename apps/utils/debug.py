from apps.models import Client

def get_negative_balance_clients():
    """
    Manfiy balansli clientlarni qaytaradi
    """
    clients = Client.objects.filter(balance__lt=0)
    return [
        {
            "id": client.id,
            "full_name": client.full_name,
            "balance": float(client.balance)
        }
        for client in clients
    ]
