def get_weather(city):

    weather_data = {
        "bangalore": 28,
        "delhi": 35,
        "mumbai": 31
    }

    # BUG 1
    # wrong key lookup

    return weather_data["city"]