from django.shortcuts import render
import requests

def showProductsapi(request):
    response = requests.get('https://medha13.pythonanywhere.com/store/api/products/')
    print(response.status_code)
    print(response.text)
    products = response.json()
    return render(request, 'weatherapp/showproductsapi.html', {'products': products})

def showWeather(request):
    weather_data = None

    if request.method == "POST":
        city = request.POST.get('city').title()

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=6a05edf9436d006074f33ce077cbc930&units=metric"

        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            weather_data = {
                'city': city,
                'temperature': data['main']['temp'],
                'description': data['weather'][0]['description'],
                'humidity' : data['main']['humidity'],
                'icon': data['weather'][0]['icon']
            }

    return render(request, 'weatherapp/searchWeather.html', {'weather': weather_data})