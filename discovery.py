import requests
import os
import json
from datetime import datetime

# --- Configuration ---
# NOTE: These credentials are required for accessing the Capital One Sandbox APIs.
# You must register an application on the Capital One DevExchange to obtain them.
# The script will use environment variables for security.
CLIENT_ID = os.environ.get("CAPONE_CLIENT_ID", "YOUR_CLIENT_ID_HERE")
CLIENT_SECRET = os.environ.get("CAPONE_CLIENT_SECRET", "YOUR_CLIENT_SECRET_HERE")

BASE_URL = "https://api-sandbox.capitalone.com"
OAUTH_TOKEN_URL = f"{BASE_URL}/oauth2/token"

# Known endpoints from documentation (all require authentication)
KNOWN_ENDPOINTS = [
    ("/deposits/products/{productId}/search", "POST", "Retrieve bank deposit product rates and features."),
    # Add other known endpoints here as they are discovered
    # ("/some/other/endpoint", "GET", "Description of the endpoint."),
]

def get_access_token():
    """
    Generates an OAuth 2.0 Client Credentials access token.
    """
    if CLIENT_ID == "YOUR_CLIENT_ID_HERE" or CLIENT_SECRET == "YOUR_CLIENT_SECRET_HERE":
        print("ERROR: CAPONE_CLIENT_ID or CAPONE_CLIENT_SECRET not set.")
        print("Please set environment variables or update the script with your credentials.")
        return None

    print(f"Attempting to retrieve access token from: {OAUTH_TOKEN_URL}")
    
    headers = {
        "Content-Type": "application/x-www-form-urlencoded"
    }
    data = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "grant_type": "client_credentials"
    }

    try:
        response = requests.post(OAUTH_TOKEN_URL, headers=headers, data=data, verify=False) # verify=False for sandbox/self-signed certs if needed
        response.raise_for_status()
        
        token_data = response.json()
        access_token = token_data.get("access_token")
        
        if access_token:
            print("SUCCESS: Access token retrieved.")
            return access_token
        else:
            print(f"ERROR: Token retrieval failed. Response: {token_data}")
            return None

    except requests.exceptions.RequestException as e:
        print(f"ERROR: Request failed during token retrieval: {e}")
        return None

def probe_endpoint(endpoint_path, method, access_token):
    """
    Probes a single API endpoint with the given method and access token.
    """
    url = f"{BASE_URL}{endpoint_path}"
    
    # Replace path parameters with a placeholder for probing
    url = url.replace("{productId}", "1") 

    print(f"\n--- Probing {method} {endpoint_path} ---")
    
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }
    
    # For POST requests, we need a minimal body, even if it's likely to fail without proper data
    data = {}
    if method == "POST":
        # The documentation suggests a request body for the search endpoint, but we'll use an empty one
        # for a basic probe to see if we get a 400 (Bad Request) instead of a 401 (Unauthorized).
        data = json.dumps({})

    try:
        if method == "GET":
            response = requests.get(url, headers=headers, timeout=10)
        elif method == "POST":
            response = requests.post(url, headers=headers, data=data, timeout=10)
        else:
            print(f"WARNING: Unsupported method {method}")
            return None

        print(f"Status Code: {response.status_code}")
        
        # Attempt to parse JSON response
        try:
            response_json = response.json()
            print(f"Response Body (Truncated): {json.dumps(response_json, indent=2)[:500]}...")
        except json.JSONDecodeError:
            print(f"Response Body (Text, Truncated): {response.text[:500]}...")

        return {
            "path": endpoint_path,
            "method": method,
            "status_code": response.status_code,
            "response_snippet": response.text[:200].replace("\n", " ")
        }

    except requests.exceptions.RequestException as e:
        print(f"ERROR: Request failed: {e}")
        return {
            "path": endpoint_path,
            "method": method,
            "status_code": "NETWORK_ERROR",
            "response_snippet": str(e)
        }

def main():
    """
    Main function to execute the API discovery process.
    """
    print(f"--- Capital One API Discovery Tool ({datetime.now().strftime('%Y-%m-%d %H:%M:%S')}) ---")
    
    access_token = get_access_token()
    
    if not access_token:
        print("\nAuthentication failed. Cannot proceed with authenticated endpoint probing.")
        print("Please ensure your CAPONE_CLIENT_ID and CAPONE_CLIENT_SECRET are correct.")
        return

    discovery_results = []
    
    for path, method, description in KNOWN_ENDPOINTS:
        result = probe_endpoint(path, method, access_token)
        if result:
            result["description"] = description
            discovery_results.append(result)

    # --- Summary Report ---
    print("\n\n--- Discovery Summary Report ---")
    for result in discovery_results:
        print(f"[{result['method']}] {result['path']}")
        print(f"  -> Status: {result['status_code']}")
        print(f"  -> Description: {result['description']}")
        print(f"  -> Snippet: {result['response_snippet']}")
        print("-" * 20)

    # Save results to a JSON file
    with open("discovery_results.json", "w") as f:
        json.dump(discovery_results, f, indent=4)
    print("\nResults saved to discovery_results.json")

if __name__ == "__main__":
    # Suppress InsecureRequestWarning for verify=False in requests
    from requests.packages.urllib3.exceptions import InsecureRequestWarning
    requests.packages.urllib3.disable_warnings(InsecureRequestWarning)
    main()
