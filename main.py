import os
import sys
import json
import urllib3
import time
import argparse
from dotenv import load_dotenv
from src import auth
from src.api_client import APIClient

# Import incident modules dynamically or statically
from src import incident_creation_dhaka
from src import incident_creation_chittagong
from src import create_girl_profile

# Disable SSL warnings for cleaner output (if needed)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Load environment variables
load_dotenv(override=True)

def main():
    parser = argparse.ArgumentParser(description="API Test Data Generator")
    parser.add_argument("count", type=int, nargs="?", default=1, help="Number of incidents to create")
    parser.add_argument("--location", choices=["dhaka", "chittagong"], default=None, help="Target location for incident creation")
    
    args = parser.parse_args()
    
    num_iterations = args.count
    location = args.location

    # Interactive selection if location not provided
    if not location:
        print("\nSelect Activity:")
        print("1. Create Incident (Dhaka/Gazipur)")
        print("2. Create Incident (Chittagong/Cox's Bazar)")
        print("3. Create Girl Profile")
        
        while True:
            choice = input("Enter choice (1, 2, or 3): ").strip()
            if choice == "1":
                activity_type = "incident"
                location = "dhaka"
                break
            elif choice == "2":
                activity_type = "incident"
                location = "chittagong"
                break
            elif choice == "3":
                activity_type = "girl_profile"
                location = "general"
                break
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")

    # Select the correct module and headers based on activity
    if activity_type == "girl_profile":
        module = create_girl_profile
        command_type = 'Bits.Selp.Application.Commands.SopnoSarothi.CreateGirlProfileCommand'
        print(f"\n--- API Test Data Generator (Activity: Create Girl Profile) ---")
    else:
        command_type = 'Bits.Selp.Application.Commands.CreateIncidentRequestCommand'
        if location == "chittagong":
            module = incident_creation_chittagong
            print(f"\n--- API Test Data Generator (Location: Chittagong/Cox's Bazar) ---")
        else:
            module = incident_creation_dhaka
            print(f"\n--- API Test Data Generator (Location: Dhaka/Gazipur) ---")

    print(f"Target: {num_iterations} incident(s)")

    # 1. Authentication
    print("Authenticating...")
    auth_response = auth.get_auth_response()
    
    if not auth_response:
        print("Failed to obtain access token. Please check your credentials in .env")
        sys.exit(1)

    token = auth_response.get('access_token')
    if not token:
        print("Error: No access_token found in response")
        sys.exit(1)
        
    print("Successfully authenticated.")

    # 2. Configuration
    api_base_url = os.getenv('API_BASE_URL')
    if not api_base_url:
        print("Error: API_BASE_URL not found in .env.")
        sys.exit(1)

    # 3. Initialize Client
    client = APIClient(base_url=api_base_url, token=token)

    # 4. Loop
    successful_requests = 0
    failed_requests = 0

    headers = {
        'x-command-type': command_type,
        'x-service-id': 'selp'
    }

    for i in range(1, num_iterations + 1):
        print(f"\n[{i}/{num_iterations}] Generating Payload...")
        
        # Generate Data using the selected module
        payload = module.generate_payload()
        
        try:
            response = client.post("api/cmd", data=payload, headers=headers)
            print(f"  > Success! Message: {response.get('Message', 'OK')}")
            successful_requests += 1
        except Exception as e:
            print(f"  > Failed: {e}")
            failed_requests += 1
        
        if num_iterations > 1:
            time.sleep(0.5) 

    print("\n--- Execution Summary ---")
    print(f"Activity/Location: {location.capitalize() if activity_type == 'incident' else 'Girl Profile'}")
    print(f"Total Attempts: {num_iterations}")
    print(f"Successful: {successful_requests}")
    print(f"Failed: {failed_requests}")

if __name__ == "__main__":
    main()
