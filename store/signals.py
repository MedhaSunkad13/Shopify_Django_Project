from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from .models import CustomerOrders, CustomerOrderDetails


@receiver(post_save, sender=CustomerOrders)
def send_order_delivery_email(sender, instance, created, **kwargs):

    # Only trigger when NOT newly created
    if not created and instance.order_status == "Delivered":

        customer_email = instance.customer_id.email_id

        # Get products in that order
        products = CustomerOrderDetails.objects.filter(order_id=instance.order_id)

        product_list = ""
        for p in products:
            product_list += f"{p.productCode.productName}\n"

        subject = "Order Delivered Successfully!"

        message = f"""
Hello Customer,

Your order has been successfully delivered.

Order ID: {instance.order_id}

Products:
{product_list}

Thank you for shopping with us!

- ShOpIfY Team
"""

        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [customer_email],
            fail_silently=False,
        )