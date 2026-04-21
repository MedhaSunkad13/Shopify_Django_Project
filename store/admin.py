from django.contrib import admin
from store.models import Admin, Customer, Product, Cart, CustomerOrders, CustomerOrderDetails, Payment
from django.utils.html import format_html

# Register your models here.
class AdminAdmin(admin.ModelAdmin):
    list_display = ["email_id", "password"]

admin.site.register(Admin, AdminAdmin)

class CustomerAdmin(admin.ModelAdmin):
    list_display = ["customer_id", "name", "address", "city", "pincode", "email_id", "phone", "password"]

admin.site.register(Customer, CustomerAdmin)

class ProductAdmin(admin.ModelAdmin):
    list_display = ["category", "productCode", "productName", "price", "stock", "photo_tag_display"]

    def photo_tag_display(self, obj):
        if obj.product_img:
            return format_html('<img src="{}" width="50" height="50" />', obj.product_img.url)
        return "No Photo"
    
    photo_tag_display.short_description = 'Photo'

admin.site.register(Product, ProductAdmin)

class CartAdmin(admin.ModelAdmin):
    list_display = ['customer_id', 'productCode', 'price', 'qty', 'amount']

admin.site.register(Cart, CartAdmin)

class CustomerOrdersAdmin(admin.ModelAdmin):
    list_display = ['order_id', 'customer_id', 'order_date', 'total_items', 'total_amt', 'shipping_charges', 'grand_total', 'order_status', 'payment_status']

admin.site.register(CustomerOrders, CustomerOrdersAdmin)

class CustomerOrderDetailsAdmin(admin.ModelAdmin):
    list_display = ['detail_id', 'order_id', 'price', 'qty', 'amount', 'order_status']

admin.site.register(CustomerOrderDetails, CustomerOrderDetailsAdmin)

class PaymentAdmin(admin.ModelAdmin):
    list_display = ['order_id', 'paymentDate', 'paymentMode', 'transaction_id']

admin.site.register(Payment, PaymentAdmin)