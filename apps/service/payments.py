from apps.models import Client, Payment

def add_payment(client_id, amount):
    client = Client.objects.get(id=client_id)

    payment = Payment.objects.create(
        client=client,
        amount=amount
    )

    client.balance += amount
    client.save()

    return {
        "client_id": client.id,
        "amount": float(amount),
        "new_balance": float(client.balance)
    }
