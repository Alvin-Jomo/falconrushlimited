# payment/views.py
import stripe
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from django.http import JsonResponse
from orders.models import Order
from .models import Payment

stripe.api_key = settings.STRIPE_SECRET_KEY

@login_required
def create_payment(request, order_id):
    order = get_object_or_404(Order, id=order_id, customer=request.user)
    
    # Calculate amount based on route and weight
    # This is a simplified calculation - adjust based on your pricing model
    amount = int(order.route.price_per_kg * order.package_weight * 100)  # Convert to cents
    
    try:
        # Create a PaymentIntent with the order amount and currency
        intent = stripe.PaymentIntent.create(
            amount=amount,
            currency='kes',
            metadata={
                'order_id': order.id,
                'customer_id': request.user.id
            },
            automatic_payment_methods={
                'enabled': True,
            },
        )
        
        # Create payment record
        payment = Payment.objects.create(
            order=order,
            stripe_payment_intent_id=intent.id,
            amount=amount / 100,  # Convert back to dollars
            status='requires_payment_method'
        )
        
        return render(request, 'payment/payment.html', {
            'order': order,
            'client_secret': intent.client_secret,
            'stripe_publishable_key': settings.STRIPE_PUBLISHABLE_KEY,
            'payment': payment
        })
        
    except Exception as e:
        return JsonResponse({'error': str(e)})

@login_required
def payment_success(request):
    payment_intent_id = request.GET.get('payment_intent')
    payment = get_object_or_404(Payment, stripe_payment_intent_id=payment_intent_id)
    
    # Retrieve the payment intent from Stripe to confirm status
    intent = stripe.PaymentIntent.retrieve(payment_intent_id)
    
    if intent.status == 'succeeded':
        payment.status = 'succeeded'
        payment.save()
        
        # Update order status to confirmed
        order = payment.order
        order.status = 'confirmed'
        order.save()
        
        return render(request, 'payment/success.html', {'order': order})
    else:
        return render(request, 'payment/failed.html', {'order': payment.order})

@login_required
def payment_webhook(request):
    payload = request.body
    sig_header = request.META['HTTP_STRIPE_SIGNATURE']
    event = None

    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
        )
    except ValueError as e:
        # Invalid payload
        return HttpResponse(status=400)
    except stripe.error.SignatureVerificationError as e:
        # Invalid signature
        return HttpResponse(status=400)

    # Handle the event
    if event['type'] == 'payment_intent.succeeded':
        payment_intent = event['data']['object']
        # Update our database
        payment = Payment.objects.get(stripe_payment_intent_id=payment_intent.id)
        payment.status = 'succeeded'
        payment.save()
        
        # Update order status
        order = payment.order
        order.status = 'confirmed'
        order.save()
        
    elif event['type'] == 'payment_intent.payment_failed':
        payment_intent = event['data']['object']
        payment = Payment.objects.get(stripe_payment_intent_id=payment_intent.id)
        payment.status = 'failed'
        payment.save()

    return HttpResponse(status=200)