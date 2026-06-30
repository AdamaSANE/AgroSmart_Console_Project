from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=100)
    quantity_in_stock = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=20, help_text="Ex: kg, sacs, caisses")
    purchase_price_unit = models.DecimalField(max_digits=10, decimal_places=2)
    selling_price_unit = models.DecimalField(max_digits=10, decimal_places=2)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.quantity_in_stock} {self.unit})"


class Transaction(models.Model):
    TRANSACTION_TYPES = [
        ("SALE", "Vente"),
        ("EXPENSE", "Dépense"),
    ]
    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_TYPES)
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    quantity = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    date = models.DateTimeField(auto_now_add=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.get_transaction_type_display()} - {self.total_amount} F"


class AIChatSession(models.Model):
    user_query = models.TextField()
    ai_response = models.TextField()
    sql_generated = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Query du {self.created_at.strftime('%d/%m/%Y')}"
