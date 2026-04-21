from store import views
from django.urls import path

urlpatterns = [

    path('register/', views.registerUser, name='register'),
    path('login/', views.login_view, name='login_view'),

    path('customer_dashboard/', views.customer_dashboard, name='customer_dashboard'),
    path('logout/', views.logout_view, name='logout_view'),

    path('products/<str:cat>/', views.showselectedproducts, name='showselectedproducts'),
    path('add/<int:pc>/', views.add_to_cart, name='add_to_cart'),

    path('save/', views.add_to_cart_save, name='add_to_cart_save'),
    path('viewCart/', views.viewCart, name='viewCart'),

    path('saveOrders/', views.save_orders, name='save_orders'),
    path('viewOrders/', views.viewOrders, name='viewOrders'),

    path('order-details/<int:oid>/', views.viewOrderDetails, name='viewOrderDetails'),
    path('make-payment/<int:oid>/', views.makePayment, name='makePayment'),

    path('cancel-order/<int:oid>/', views.cancelOrder, name='cancelOrder'),
    path('remove', views.remove_from_cart, name='remove_from_cart'),

    path('change-password/', views.change_password, name='change_password'),
    path('forgot-password/', views.forgot_password, name='forgot_password'),

    path('admin-login/', views.admin_login, name='admin_login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),

    path('download-pdf/<int:oid>/', views.download_pdf, name='download_pdf'),
    path('api/products/', views.product_list, name='product_list'),
]