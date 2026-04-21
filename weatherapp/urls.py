from weatherapp import views
from django.urls import path

urlpatterns = [
    path('showproductsapi/', views.showProductsapi, name='showproductsapi'),
    path('showWeather/', views.showWeather, name='show_weather')
]