import requests
import os
from dotenv import load_dotenv

load_dotenv(override=True)

def get_access_token():
    url = os.getenv('AUTH_URL')
    payload = {
        'grant_type': 'password',
        'client_id': os.getenv('CLIENT_ID'),
        'client_secret': os.getenv('CLIENT_SECRET'),
        'scope': os.getenv('SCOPE'),
        'username': os.getenv('USERNAME'),
        'password': os.getenv('PASSWORD')
    }
    headers = {
        'Content-Type': 'application/x-www-form-urlencoded',
        'x-service-id': 'selp'
    }

    try:
        response = requests.post(url, data=payload, headers=headers)
        response.raise_for_status()
        token = response.json().get('access_token')
        if not token:
            print("Error: No access_token found in response")
            print(response.json())
            return None
        return token
    except requests.exceptions.RequestException as e:
        print(f"Authentication failed: {e}")
        if hasattr(e, 'response') and e.response is not None:
             print(f"Response: {e.response.text}")
        return None

def get_auth_response():
    url = os.getenv('AUTH_URL')
    payload = {
        'grant_type': 'password',
        'client_id': os.getenv('CLIENT_ID'),
        'client_secret': os.getenv('CLIENT_SECRET'),
        'scope': os.getenv('SCOPE'),
        'username': os.getenv('USERNAME'),
        'password': os.getenv('PASSWORD')
    }
    headers = {
        'Content-Type': 'application/x-www-form-urlencoded',
        'x-service-id': 'selp'
    }

    try:
        response = requests.post(url, data=payload, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Authentication failed: {e}")
        if hasattr(e, 'response') and e.response is not None:
             print(f"Response: {e.response.text}")
        return None

if __name__ == "__main__":
    token = get_access_token()
    if token:
        print("Success! Access Token retrieved.")
        print(f"Token (first 20 chars): {token[:20]}...")
