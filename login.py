import requests
import json
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# API Endpoint
url = "https://localhost:443/slmobileApi/"

# API Key
api_credentials = {
    "UserName": "eeAPI",
    "AppKey": "TEST",
    "Password": "$electLine",
}

# Headers
headers = {
    "Authorization": api_key,
    "Content-Type": "application/json"
}

try:
    login_response = requests.post(
        url + 'Login',
        headers={'Content-Type': 'application/json'},
        json=api_credentials,
        verify=False
    )
    
    login_data = login_response.json()
    
    token = login_data['AccessToken']
    
    header_for_future_requests = {
        'AUTHORIZATION': 'LoginId ' + token,
        'ACCEPT': 'application/json',
        'Content-Type': 'application/json'
    }
  
except requests.exceptions.RequestException as e:
    print(f"Fehler: {e}")