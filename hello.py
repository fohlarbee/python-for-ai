import requests

url = "https://www.google.com"
response = requests.get(url)
print(response.status_code)

age = 25 
has_license = False

my_list = [ "Alice", 25, age, has_license, True, False, "Bob", 30, 40, 50, 60, 70, 80, 90, 100]

my_list[0] = "Charlie"
my_list.append("David")
my_list.remove("Bob")
my_list.pop()

# print(my_list) 




# We need coordinates to get weather data
latitude = 48.85   # Paris latitude
longitude = 2.35   # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"


# Make the request
response = requests.get(url)
data = response.json()

print(data)

