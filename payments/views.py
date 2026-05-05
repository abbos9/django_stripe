from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
import stripe
from django.conf import settings
from .models import Item

# Create your views here.

def item_detail(request, id):
	item = get_object_or_404(Item, id = id)
	return render(request, 'payments/item_detail.html', {'item': item, 'stripe_public_key': settings.STRIPE_PUBLIC_KEY})

def buy_item(request, id):
	item = get_object_or_404(Item, id = id)
	stripe.api_key = settings.STRIPE_SECRET_KEY
	session = stripe.checkout.Session.create(
		payment_method_types = ['card'],
		line_items = [{
			'price_data': {
				'currency': item.currency,
				'product_data': {
					'name': item.name,
					'description': item.description,
				},
				'unit_amount': int(item.price * 100),  # Stripe expects cents
			},
			'quantity': 1,
		}],
		mode = 'payment',
		success_url = request.build_absolute_uri('/success/'),
		cancel_url = request.build_absolute_uri('/cancel/'),
	)
	return JsonResponse({'id': session.id})
