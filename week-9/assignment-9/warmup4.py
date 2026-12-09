import requests

url = "https://thisurldoesnotexist.example.com"

try:
    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        print(f"Error: The server returned status code {response.status_code}.")
    else:
        print("Success! Response:", response.json())

except requests.exceptions.RequestException:
    print("Error: Could not reach the server. Check your connection and try again.")