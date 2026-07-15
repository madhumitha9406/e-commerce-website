from django.urls import path
from . import views

urlpatterns = [
    path('success/', views.order_success, name='order_success'),
    path('history/', views.order_history, name='order_history'),
    path('invoice/', views.invoice, name='invoice'),
]
