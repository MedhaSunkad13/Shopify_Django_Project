from django.shortcuts import render, redirect
from store.models import Customer, Product, Cart, CustomerOrders, CustomerOrderDetails, Payment
from django.contrib.auth.models import User
from django.contrib import messages
from decimal import Decimal
from django.http import HttpResponse, JsonResponse
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from datetime import datetime
from django.template.loader import get_template
from xhtml2pdf import pisa
# from io import BytesIO
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import ProductSerializer
# import requests
import random

# Create your views here.

def registerUser(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        name = request.POST.get("name")
        email = request.POST.get("email")
        address = request.POST.get("address")
        city = request.POST.get("city")
        pincode = request.POST.get("pin")
        phone = request.POST.get("phone")

        # print("USERNAME: ", username)

        #Check if username already exists
        if User.objects.filter(username=username).exists():
            return render(request, 'store/register.html', {'error' : "Username already registered!"})

        #Create username and password only
        user = User.objects.create_user(username=username, password=password)

        #create customer with contact and email
        # model_field = value from views or forms
        Customer.objects.create(user=user, name=name, address=address, city=city, pincode=pincode, phone=phone, email_id=email)
        return redirect('login_view')

    return render(request, 'store/register.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        #authenticate user
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            #Redirect to home/dashboard after logging in
            return redirect('customer_dashboard')
        else:
            return render(request, 'store/loginForm.html', {'error' : "Invalid username or password"})

    return render(request, 'store/loginForm.html')

def admin_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        request.user = authenticate(request, username=username, password=password)

        if request.user is not None:
            login(request, request.user)

            if request.user.is_staff:
                return redirect("admin_dashboard")
            else:
                return render(request, 'store/admin_login.html', {'error' : "Not authorized "})
        else:
            return render(request, 'store/admin_login.html', {'error' : "Invalid credentials"})

    return render(request, 'store/admin_login.html')

@login_required
def admin_dashboard(request):

    if not request.user.is_staff:
        return redirect('admin_login')

    total_customers = Customer.objects.count()

    total_sales = CustomerOrders.objects.count()

    total_amount = CustomerOrders.objects.aggregate(
        total=Sum('grand_total')
    )['total'] or Decimal('0')

    return render(request, 'store/admin_dashboard.html', {
        'total_customers': total_customers,
        'total_sales': total_sales,
        'total_amount': total_amount
    })

# @login_required
# def customer_dashboard(request):
#     customer = Customer.objects.filter(user=request.user).first()
#     return render(request, 'store/customer_dashboard.html', {'customer': customer})

def logout_view(request):
    logout(request) #this clears session
    return redirect('login_view') #redirect back to login page

@login_required
def customer_dashboard(request):
    #Step-1 get all the produts
    all_products = Product.objects.all()

    #Step-2 Create an empty set so that it can avoid duplicate categories
    categories = set()
    for product in all_products:
        categories.add(product.category)

    #Step-3: Prepare data to send to template based on category
    category_cards = []
    for category in categories:
        #Get all products of one category
        #models = for loop var
        products = Product.objects.filter(category = category)

        #Pick one random product
        product = random.choice(products)

        category_cards.append({'category' : category, 'image' : product.product_img.url if product.product_img else None})

    return render(request, 'store/customer_dashboard.html', {'category_cards' : category_cards})

def showselectedproducts(request, cat):
    products = Product.objects.filter(category = cat)
    return render(request, 'store/categories.html', {'category' : cat, 'products': products})

def add_to_cart(request, pc):
    product = Product.objects.get(productCode = pc)
    return render(request, 'store/addToCart.html', {'product' : product, 'productCode' : pc})

def remove_from_cart(request):
    if request.method == "POST":
      cart_id = request.POST.get("cart_id")

      try:
        cart_item = Cart.objects.get(id = cart_id, customer_id = request.user.customer)
        cart_item.delete()
      except Cart.DoesNotExist:
         pass
    return redirect("viewCart")

@login_required
def add_to_cart_save(request):
    if not hasattr(request.user, 'customer'):
        messages.error(request, "Please login again!")
        return redirect('customer_dashboard')

    productid = request.POST.get("pid")
    quantity = request.POST.get("qty")

    cid = request.user.customer

    # Get product object
    product = Product.objects.filter(productCode=productid).first()

    if not product:
        messages.error(request, "Invalid Product")
        return redirect('customer_dashboard')

    quantity = int(quantity)
    if quantity > product.stock:
        messages.error(request, "Not enough stock!")
        return redirect('customer_dashboard')

    # Get price from product
    price = product.price

    # Calculate amount
    amount = price * quantity

    #If the same product exists in the cart
    existing = Cart.objects.filter(customer_id=cid, productCode=product).first()

    if existing:
        existing.qty += quantity
        existing.amount = existing.qty * existing.price
        existing.save()
    else:
        Cart.objects.create(
            productCode=product,
            price=price,
            qty=quantity,
            amount=amount,
            customer_id = cid,
        )

    return redirect('viewCart')

def viewCart(request):
    if not hasattr(request.user, 'customer'):
        messages.error(request, "Please login again!")
        return redirect('customer_dashboard')

    cart = Cart.objects.filter(customer_id=request.user.customer)

    total = cart.aggregate(total=Sum('amount'))['total'] or Decimal('0')

    return render(request, 'store/viewCart.html', {
        'cart': cart,
        'total': total
    })

def save_orders(request):
    if not hasattr(request.user, 'customer'):
        messages.error(request, "Please login again!")
        return redirect('customer_dashboard')

    customer = request.user.customer
    cart_id = request.POST.get("cart_id")

    #Get customer field from cart model object
    cart_items = Cart.objects.filter( id = cart_id, customer_id = customer )

    if not cart_items.exists():
        return redirect('viewCart')

    #Get quantity from cart to calculate total items
    totalItems = cart_items.aggregate(total = Sum('qty'))['total'] or Decimal('0')

    #Get the amount from the cart and calculate the total amount
    totalAmt = cart_items.aggregate(totalAmt=Sum('amount'))['totalAmt'] or Decimal('0')

    #Calculate shipping charges
    shipping_charges = totalAmt * Decimal('0.05')

    #Calculate grand total
    grandTot = totalAmt + shipping_charges

    order = CustomerOrders.objects.create(
            customer_id=customer,
            order_date=datetime.now(),
            total_items=totalItems,
            total_amt = totalAmt,
            shipping_charges = shipping_charges,
            grand_total = grandTot,
            order_status = "new",
            payment_status = "pending"
    )

    for item in cart_items:
        CustomerOrderDetails.objects.create(
            order_id = order,
            productCode=item.productCode,
            price = item.price,
            qty = item.qty,
            amount = item.amount,
            # order_status="new"
        )

    cart_items.delete()

    return redirect("viewOrders")

def viewOrders(request):
    if not hasattr(request.user, 'customer'):
        messages.error(request, "Please login again!")
        return redirect('customer_dashboard')

    orders = CustomerOrders.objects.filter(customer_id=request.user.customer)
    return render(request, 'store/viewOrders.html', {'orders' : orders})

def viewOrderDetails(request, oid):
    if not hasattr(request.user, 'customer'):
        messages.error(request, "Please login again!")
        return redirect('customer_dashboard')

    order_details = CustomerOrderDetails.objects.filter(order_id__order_id=oid)
    # print("OID:", oid)
    # print("DATA:", order_details)
    return render(request, 'store/viewOrderDetails.html', {'order_details' : order_details, 'order_id' : oid})

def forgot_password(request):
    if request.method == "POST":
        username = request.POST.get("username")
        new_password = request.POST.get("new_password")

        user = User.objects.filter(username=username).first()

        if user:
            user.set_password(new_password)
            user.save()
            return redirect('login_view')
        else:
            return render(request, 'store/forgot.html', {'error': 'User not found'})

    return render(request, 'store/forgot.html')

def makePayment(request, oid):

    customer = request.user.customer
    #models = parameter, models = views(above)
    order = CustomerOrders.objects.get(order_id=oid, customer_id=customer)

    if request.method == "GET":
        return render(request, 'store/payment.html', {'order': order})

    elif request.method == "POST":
        pay_mode = request.POST.get("mode")

        Payment.objects.create(
            order_id=order,
            paymentDate=datetime.now(),
            paymentMode=pay_mode,
            amount_paid=order.grand_total
        )

        order.payment_status = "Paid"
        order.save()

        return redirect('viewOrders')

def cancelOrder(request, oid):
    orders = CustomerOrders.objects.get(order_id = oid, customer_id=request.user.customer)

    orders.order_status = "Cancelled"
    orders.save()

    order_items = CustomerOrderDetails.objects.filter(order_id=orders)

    for item in order_items:
        product = item.productCode
        product.stock += item.qty
        product.save()

    return redirect("viewOrders")

@login_required
def change_password(request):
    if request.method == "POST":
        old_password = request.POST.get("old_pswd")
        new_password = request.POST.get("new_pswd")
        confirm_password = request.POST.get("confirm_pswd")

        user = request.user

        print("Updated Password: ", user.password)

        if not user.check_password(old_password):
            messages.error(request, "Old password is incorrect")
            return redirect("change_password")

        if new_password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect("change_password")

        # UPDATE PASSWORD
        user.set_password(new_password)
        user.save()

        update_session_auth_hash(request, user)

        messages.success(request, "Password changed successfully!")
        return redirect("customer_dashboard")

    return render(request, 'store/changePassword.html')

@api_view(['GET', 'POST'])
def product_list(request):
    if request.method == 'GET':
        # get all the products from db
        products = Product.objects.all()
        #Convert data to json using serializer
        serializer = ProductSerializer(products, many=True)

        return Response(serializer.data)
    elif request.method == 'POST':
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

def download_pdf(oid):
    order_details = CustomerOrderDetails.objects.filter(order_id=oid)

    template = get_template('store/pdf_template.html')
    html = template.render({'order_details': order_details})

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="order_{oid}.pdf"'

    pisa_status = pisa.CreatePDF(html, dest=response)

    if pisa_status.err:
        return HttpResponse('Error generating PDF')

    return response