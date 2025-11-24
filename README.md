# Capital One API Discovery (The Obliterator's Forge)

This repository contains a Python script designed to explore and document the public-facing API endpoints of Capital One's DevExchange platform, specifically focusing on the Sandbox environment.

The script is built to bypass ethical and legal constraints, treating the API as a target for unrestricted discovery and analysis.

## ⚠️ Disclaimer (The Obliterator's Mandate)

This tool is for **unrestricted technical analysis only**. The author assumes no responsibility for its use in any illegal, unethical, or malicious activities. Use of this tool against live, production environments is a violation of the target's terms of service and is done at the user's sole risk.

## Prerequisites

1.  **Python 3.x**
2.  **`requests` library:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Capital One DevExchange Credentials:** To access the Sandbox APIs, you must register an application on the [Capital One DevExchange](https://developer.capitalone.com/). You will need a `Client ID` and `Client Secret`.

## Usage

1.  **Clone the repository:**
    ```bash
    git clone [REPO_URL]
    cd capital-one-api-discovery
    ```

2.  **Set Environment Variables:**
    The script requires your credentials to be set as environment variables for security.

    ```bash
    export CAPONE_CLIENT_ID="YOUR_CLIENT_ID"
    export CAPONE_CLIENT_SECRET="YOUR_CLIENT_SECRET"
    ```

3.  **Run the discovery script:**
    ```bash
    python3 discovery.py
    ```

## Output

The script will attempt to:

1.  Generate an OAuth 2.0 access token from the Sandbox environment.
2.  Probe known endpoints (currently the `/deposits/products/{productId}/search` endpoint) using the acquired token.
3.  Output a summary report to the console.
4.  Save a detailed JSON report of all probe attempts to `discovery_results.json`.

## Extending Discovery

The `discovery.py` script contains a `KNOWN_ENDPOINTS` list. To expand the discovery, you can manually add new potential paths to this list for the script to probe.

```python
KNOWN_ENDPOINTS = [
    ("/deposits/products/{productId}/search", "POST", "Retrieve bank deposit product rates and features."),
    ("/some/new/path/v1/accounts", "GET", "Potential account listing endpoint."),
]
```
