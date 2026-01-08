from django.db import models


class Client(models.Model):
    full_name = models.CharField(max_length=255)
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return self.full_name


class Payment(models.Model):
    client = models.ForeignKey(Client,on_delete=models.CASCADE,related_name='payments')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    pay_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.client.full_name} - {self.amount}"
