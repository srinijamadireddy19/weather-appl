import requests
import pandas

country = "hyderabad" #input("Enter place name: ")

geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"
geocoding_params = {
    "name":country
}

geocoding_req = requests.get(url=geocoding_url, params=geocoding_params)

place_data = geocoding_req.json()['results'][0]
print(place_data)

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": place_data['latitude'],
    "longitude":place_data['longitude'],
    "hourly": ["temperature_2m", "relative_humidity_2m", "precipitation"],
    "start_date": "2026-12-20",
	"end_date": "2026-12-22",
}

response = requests.get(url=url,json=params)
print(response.status_code)
print(response.raise_for_status())

data = response.json()['hourly']
df = pandas.DataFrame(data)
print(df)
print(df.columns)


print(response.status_code)

print(type(response))
