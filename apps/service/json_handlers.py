from apps.service.payments import add_payment

def add_payment_from_json(data):
    """
    data = dict yoki bytes
    """
    import json
    if isinstance(data, bytes):
        data = json.loads(data)

    client_id = data.get("client_id")
    amount = data.get("amount")

    if client_id is None or amount is None:
        raise ValueError("client_id and amount are required")

    return add_payment(client_id, amount)
