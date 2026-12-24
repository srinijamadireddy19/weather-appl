import requests
import pandas 
from datetime import date, timedelta

country = "hyderabad" #input("Enter place name: ")

geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"
geocoding_params = {
    "name":country
}

geocoding_req = requests.get(url=geocoding_url, params=geocoding_params)

place_data = geocoding_req.json()['results'][0]
print(place_data)

url = "https://api.open-meteo.com/v1/forecast"

headers = {
    "Accept": "application/json",
}

params = {
    "latitude": place_data['latitude'],
    "longitude":place_data['longitude'],
    "hourly": ["temperature_2m", "relative_humidity_2m", "precipitation"],
    "start_date": date.today() - timedelta(days=1),
	"end_date": date.today() + timedelta(days=1),
}

response = requests.get(url=url,params=params,headers=headers)
print(response.status_code)
print(response.raise_for_status())

data = response.json()['hourly']
df = pandas.DataFrame(data)
print(df)
print(df.columns)


print(response.status_code)

print(response.request.headers)
