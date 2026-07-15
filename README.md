# Ecommerce Site

A basic Django e-commerce site scaffold with product listing, cart, checkout, user authentication, and order support.

## Project structure

- `ecommerce_site/` — Django project configuration
- `store/` — storefront app with products, cart, checkout, and profile pages
- `accounts/` — authentication and user management app
- `orders/` — order processing and order history app

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Features included

- Product listing and detail pages
- Shopping cart workflow
- Checkout and order processing
- User registration and login
- Basic profile and order history pages
