import requests

print("=== Weather Lookup ===\n")

city = input("Enter city name: ")

# fetch weather data from wttr.in (no API key needed)
url = f"https://wttr.in/{city}?format=3"

try:
    response = requests.get(url, timeout=5)
    
    if response.status_code == 200:
        print(f"\nCurrent weather:")
        print(response.text)
    else:
        print(f"\n⚠️  Could not fetch weather data (Status: {response.status_code})")
        
except requests.exceptions.RequestException as e:
    print(f"\n⚠️  Error connecting to weather service: {e}")

print("\n--- End of weather lookup ---")