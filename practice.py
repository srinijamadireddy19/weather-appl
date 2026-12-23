import requests


## GET method 
print("GET method")
url = "https://jsonplaceholder.typicode.com/posts/5"

try:
    response = requests.get(url,timeout=5)
    if response.ok:
        data = response.json()
        print(data)
        
        print(response.status_code)
        print(response.request.headers)
        print(response.headers.get('Content-Type'))
    else:
        response.raise_for_status()

    
except requests.exceptions.ConnectionError:
    print("Unable to connect to the server. Please check your internet connection.")

except requests.exceptions.HTTPError :
    print(f"HTTP error occurred: {response.status_code} - {response.reason}")

except requests.exceptions.Timeout:
    print("The request timed out. Please try again later.")
    
except requests.exceptions.RequestException :
    print("An error occurred while handling the request. Please try again later.")
print() 
print("_________")
print()
'''
## POST method
print("POST method")

url = "https://jsonplaceholder.typicode.com/posts"

headers = {
    "Content-Type": "application/x-www-form-urlencoded",
    "accept": "application/json"
}

data = {
    "title":"foo",
    "body": "bar",
    "userId": 11
}

response = requests.post(url, data=data,headers=headers)

print(response.status_code)
print(response.text)
print(response.request.headers)
print(response.headers.get('Content-Type'))
print(response.headers)


print()
print("_________")
print()


## PUT method
print("PUT method")

url = "https://jsonplaceholder.typicode.com/posts/3"

data = {
    "title":"foo",
    "body": "bara",
    "userId": 11
}

response = requests.put(url, json=data)

print(response.status_code)
print(response.json())

print()
print("_________")
print()


#PATCH method
print("PATCH method")

url = "https://jsonplaceholder.typicode.com/posts/4"

payload = {
    "title" : "changed title"
}

response = requests.patch(url, json=payload)

print(response.status_code)
print(response.json())



## DELETE method
print()
print("_________")
print()
print("DELETE method")

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.delete(url)

print(response.status_code)
print(response.json())
'''