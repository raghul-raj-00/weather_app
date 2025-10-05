import requests
from django.shortcuts import render


def main(request):
    weather_data = None
    if request.method == 'POST':
        city = request.POST.get('city')
        api_key='60350b589960b9af43f65103b82a5dce'
        url=f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'
        res = requests.get(url)
        data= res.json()
        if res.status_code == 200:
            weather_data = {
                'city': city.title(),
                'temp': data['main']['temp'],
                'description': data['weather'][0]['description'].title(),
                'country': data['sys']['country'],
                'humidity': data['main']['humidity'],
                'wind_speed': data['wind']['speed'],
            }
        else:
            weather_data = {'error':'City not found. Please try again after some time.'}
    return render(request, 'main.html', {'weather': weather_data})

