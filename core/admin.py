from django.contrib import admin

from .models import AIChatSession, Product, Transaction

admin.site.register(Product)
admin.site.register(Transaction)
admin.site.register(AIChatSession)
