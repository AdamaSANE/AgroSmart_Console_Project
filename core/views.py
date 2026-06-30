import json

from django.db.models import Sum
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie

from .ai_service import ask_agro_copilot
from .models import AIChatSession, Product, Transaction


@ensure_csrf_cookie
def dashboard_view(request):
    total_sales = Transaction.objects.filter(transaction_type="SALE").aggregate(Sum("total_amount"))["total_amount__sum"] or 0
    total_expenses = Transaction.objects.filter(transaction_type="EXPENSE").aggregate(Sum("total_amount"))["total_amount__sum"] or 0
    cash_flow = total_sales - total_expenses

    products = Product.objects.all().order_by("name")
    recent_transactions = Transaction.objects.all().order_by("-date")[:5]
    chat_history = AIChatSession.objects.all().order_by("-created_at")[:10]

    context = {
        "total_sales": total_sales,
        "total_expenses": total_expenses,
        "cash_flow": cash_flow,
        "products": products,
        "recent_transactions": recent_transactions,
        "chat_history": reversed(list(chat_history)),
    }
    return render(request, "agro/dashboard.html", context)


def chat_api_view(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            user_message = data.get("message", "").strip()
            if not user_message:
                return JsonResponse({"error": "Message vide."}, status=400)

            ai_response, generated_sql = ask_agro_copilot(user_message)
            return JsonResponse({"response": ai_response, "sql": generated_sql})
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
    return JsonResponse({"error": "Méthode non autorisée."}, status=405)
