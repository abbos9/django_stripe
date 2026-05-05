# Stripe Django Payment System

This is a Django application that integrates with Stripe for payment processing.

## Features

- Django model `Item` with fields: name, description, price, currency
- API endpoints:
  - GET /item/{id}: Displays item details with a Buy button
  - GET /buy/{id}: Creates a Stripe Checkout Session and returns session ID
- Django Admin panel for managing items
- Uses environment variables for Stripe keys
- Docker support

## Setup

1. Clone the repository
2. Create a virtual environment: `python -m venv .venv`
3. Activate it: `source .venv/bin/activate`
4. Install dependencies: `pip install -e .`
5. Set environment variables:
   - `STRIPE_PUBLIC_KEY`
   - `STRIPE_SECRET_KEY`
6. Run migrations: `python manage.py migrate`
7. Create superuser: `python manage.py createsuperuser`
8. Run server: `python manage.py runserver`

## Usage

- Access admin at /admin/ with superuser credentials
- Create items in admin
- Visit /item/1/ to see item page and buy

## Docker

To run with Docker:

1. Build image: `docker build -t stripe-django .`
2. Run container: `docker run -p 8000:8000 -e STRIPE_PUBLIC_KEY=your_key -e STRIPE_SECRET_KEY=your_secret stripe-django`

## Deployment

Example deployed at: [Add your deployment link here]

Admin credentials: admin / admin (change in production!)