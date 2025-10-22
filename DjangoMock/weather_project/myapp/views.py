from django.http import JsonResponse

def get_weather_from_api(city):
    # Simulated external API call
    pass

def weather_view(request, city):
    temperature = get_weather_from_api(city)
    return JsonResponse({"city": city, "temperature": temperature})
