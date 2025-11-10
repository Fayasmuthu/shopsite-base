from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.view_cart, name='view_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('partner/', views.partner_dashboard, name='partner_dashboard'),
    path('partner/assign/<int:order_id>/', views.assign_delivery, name='assign_delivery'),
    path('delivery/', views.delivery_dashboard, name='delivery_dashboard'),
    path('delivery/mark/<int:order_id>/', views.mark_delivered, name='mark_delivered'),
]
