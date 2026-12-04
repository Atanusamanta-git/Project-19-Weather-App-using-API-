import requests

def get_weather(city):
    api_key="5ccf53340fffc8395450b3a0df4552ff"
    url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

    try:
        respons=requests.get(url)
        data=respons.json()
        if respons.status_code==200:
        
            print(f"Weather in {data['name']},{data['sys']['country']}:")
            print(f"Tempareture: {data['main']['temp']}°c")
            print(f"Humidity: {data['main']['humidity']}%")
            print(f"Weather: {data['weather'][0]['description']}")
            print(f"Wind Speed: {data['wind']['speed']}m/s")
        else:
            print(f"City {city} not found")
    except Exception as e:
        print(f"Something went wrong:{e}")
if __name__=="__main__":
    city=input("Enter The City Name: ")
    get_weather(city)