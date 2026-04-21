from django.db import models
from datetime import datetime
from django.contrib.auth.models import User

# Create your models here.
class Admin(models.Model):
    email_id = models.EmailField(max_length=50, primary_key=True)
    password = models.CharField(max_length=12)

class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    customer_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=20)
    address = models.CharField(max_length=100, default='')
    city = models.CharField(max_length=15, default='')
    pincode = models.CharField(max_length=6, default='')
    email_id = models.EmailField(max_length=50, unique=True)
    phone = models.CharField(max_length=10)
    password = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.name}"
    
class Product(models.Model):
    category = models.CharField(max_length=30)
    productCode = models.AutoField(primary_key=True)
    productName = models.CharField(max_length=30)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    product_img = models.ImageField(upload_to="images/", default='')

    def __str__(self):
        return f"{self.productName}"
    
class Cart(models.Model):
    customer_id = models.ForeignKey(Customer, db_column='customer_id', on_delete=models.CASCADE)
    productCode = models.ForeignKey(Product, db_column='productCode', on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    qty = models.IntegerField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)

class CustomerOrders(models.Model):
    ORDER_STATUS = [
        ('new', 'new'),
        ('Processing' , 'Processing'),
        ('Dispatched', 'Dispatched'),
        ('Delivered' , 'Delivered'),
        ('Cancel', 'Cancel')
    ]
    order_id = models.AutoField(primary_key=True)
    customer_id = models.ForeignKey(Customer, db_column='customer_id', on_delete=models.CASCADE)
    order_date = models.DateTimeField(default=datetime.now, blank=True)
    total_items = models.IntegerField()
    total_amt = models.DecimalField(max_digits=10, decimal_places=2)
    shipping_charges = models.DecimalField(max_digits=10, decimal_places=2)
    grand_total = models.DecimalField(max_digits=10, decimal_places=2)
    order_status = models.CharField(max_length=10, default='new', choices=ORDER_STATUS)
    payment_status = models.CharField(max_length=10, default='pending')

    def _str_(self):
        return f"Order #{self.order_id} - {self.customer_id}"

class CustomerOrderDetails(models.Model):
    ORDER_STATUS = [
        ('new', 'new'),
        ('Processing' , 'Processing'),
        ('Dispatched', 'Dispatched'),
        ('Delivered' , 'Delivered'),
        ('Cancel', 'Cancel')
    ]

    detail_id = models.AutoField(primary_key=True)
    order_id = models.ForeignKey(CustomerOrders, db_column='order_id', on_delete=models.CASCADE)
    productCode = models.ForeignKey(Product, db_column='productCode', on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    qty = models.IntegerField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    order_status = models.CharField(max_length=10, default='new', choices=ORDER_STATUS)

class Payment(models.Model):
    order_id = models.ForeignKey(CustomerOrders, db_column='order_id', on_delete=models.CASCADE)
    paymentDate = models.DateTimeField(default=datetime.now, blank=True)
    paymentMode = models.CharField(max_length=10)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    transaction_id = models.AutoField(primary_key=True)