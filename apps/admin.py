from django.contrib import admin
from .models import Client, Payment


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'balance')
    search_fields = ('full_name',)
    list_filter = ('balance',)
    ordering = ('-balance',)
    readonly_fields = ('id',)


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'client', 'amount', 'pay_date')
    search_fields = ('client__full_name',)
    list_filter = ('pay_date',)
    ordering = ('-pay_date',)
    readonly_fields = ('id', 'pay_date')
