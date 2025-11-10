from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from catalog.models import Product
from .models import Order, OrderItem, DeliveryAssignment
from .utils import role_required

def _get_cart(session):
    return session.setdefault('cart', {})

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True)
    cart = _get_cart(request.session)
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session.modified = True
    messages.success(request, f'Added {product.name} to cart.')
    return redirect('catalog:product_list')

def view_cart(request):
    cart = _get_cart(request.session)
    items = []
    total = Decimal('0.00')
    for pid, qty in cart.items():
        p = get_object_or_404(Product, id=pid)
        subtotal = p.price * qty
        items.append({'product': p, 'qty': qty, 'subtotal': subtotal})
        total += subtotal
    return render(request, 'orders/cart.html', {'items': items, 'total': total})

@login_required
@role_required('CUSTOMER')
def checkout(request):
    cart = _get_cart(request.session)
    if request.method == 'POST':
        address = request.POST.get('address', '').strip()
        if not address:
            messages.error(request, 'Address is required.')
            return redirect('orders:checkout')
        if not cart:
            messages.error(request, 'Cart is empty.')
            return redirect('catalog:product_list')
        order = Order.objects.create(customer=request.user, address=address, status=Order.Status.CONFIRMED)
        total = Decimal('0.00')
        for pid, qty in cart.items():
            p = Product.objects.get(id=pid)
            qty = int(qty)
            OrderItem.objects.create(order=order, product=p, quantity=qty, price=p.price)
            total += p.price * qty
            p.stock = max(0, p.stock - qty)
            p.save()
        order.total_amount = total
        order.save()
        request.session['cart'] = {}
        messages.success(request, f'Order #{order.id} placed!')
        return redirect('accounts:dashboard')
    return render(request, 'orders/checkout.html')

@login_required
@role_required('PARTNER')
def partner_dashboard(request):
    products = Product.objects.filter(partner=request.user)
    orders = Order.objects.filter(items__product__partner=request.user).distinct().order_by('-created_at')
    return render(request, 'orders/partner_dashboard.html', {'products': products, 'orders': orders})

@login_required
@role_required('DELIVERY')
def delivery_dashboard(request):
    assignments = DeliveryAssignment.objects.filter(delivery_boy=request.user).select_related('order').order_by('-assigned_at')
    return render(request, 'orders/delivery_dashboard.html', {'assignments': assignments})

@login_required
@role_required('PARTNER')
def assign_delivery(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    if request.method == 'POST':
        from accounts.models import User
        delivery_id = request.POST.get('delivery_boy')
        delivery = get_object_or_404(User, id=delivery_id, role='DELIVERY')
        DeliveryAssignment.objects.update_or_create(order=order, defaults={'delivery_boy': delivery})
        order.status = Order.Status.OUT_FOR_DELIVERY
        order.save()
        messages.success(request, f'Assigned Order #{order.id} to {delivery.username}.')
        return redirect('orders:partner_dashboard')
    from accounts.models import User
    boys = User.objects.filter(role='DELIVERY')
    return render(request, 'orders/assign_delivery.html', {'order': order, 'boys': boys})

@login_required
@role_required('DELIVERY')
def mark_delivered(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    order.status = Order.Status.DELIVERED
    order.save()
    messages.success(request, f'Order #{order.id} marked delivered.')
    return redirect('orders:delivery_dashboard')
