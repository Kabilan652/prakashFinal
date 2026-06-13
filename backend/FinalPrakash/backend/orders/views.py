import json
import razorpay
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db import IntegrityError
from .models import Order, Transaction

client = razorpay.Client(
    auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
)

# ---------------- CREATE ORDER ----------------

@csrf_exempt
def create_order(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST required"}, status=400)

    try:
        data = json.loads(request.body)

        amount_rupees = int(data.get("amount", 0))
        if amount_rupees <= 0:
            return JsonResponse({"error": "Invalid amount"}, status=400)

        amount_paise = amount_rupees * 100

        razorpay_order = client.order.create({
            "amount": amount_paise,
            "currency": "INR",
            "payment_capture": 1
        })

        Order.objects.create(
            order_id=razorpay_order["id"],
            name=data.get("name", ""),
            address=data.get("address", ""),
            pincode=data.get("pincode", ""),
            total_amount=amount_rupees,
            status="PENDING"
        )

        return JsonResponse({
            "order_id": razorpay_order["id"],
            "amount": amount_paise
        })

    except IntegrityError:
        return JsonResponse({"error": "Order already exists"}, status=409)

    except Exception as e:
        print("Razorpay Error:", str(e))
        return JsonResponse({"error": str(e)}, status=500)


# ---------------- VERIFY PAYMENT ----------------

@csrf_exempt
def verify_payment(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST required"}, status=400)

    try:
        data = json.loads(request.body)

        client.utility.verify_payment_signature(data)

        order = Order.objects.get(order_id=data["razorpay_order_id"])

        Transaction.objects.create(
            order=order,
            transaction_id=data["razorpay_payment_id"],
            amount=order.total_amount,
            status="PAID"
        )

        order.status = "PAID"
        order.save()

        return JsonResponse({
            "status": "PAID",
            "order_id": order.order_id
        })

    except razorpay.errors.SignatureVerificationError:
        return JsonResponse({"status": "FAILED"}, status=400)

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
