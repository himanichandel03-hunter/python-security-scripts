
import requests

# Website URL
url = "https://example.com"

# Send GET request
response = requests.get(url)

# Display response
print("Status Code:", response.status_code)

print("Response Headers:")
print(response.headers)

print("Website Content:")
print(response.text[:500])
