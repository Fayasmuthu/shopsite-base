from django.contrib import admin
from .models import Order, OrderItem, DeliveryAssignment

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id','customer','status','created_at','total_amount')
    list_filter = ('status','created_at')
    inlines = [OrderItemInline]

@admin.register(DeliveryAssignment)
class DeliveryAssignmentAdmin(admin.ModelAdmin):
    list_display = ('order','delivery_boy','assigned_at')
