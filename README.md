# Capital One API Discovery (The Obliterator's Forge)

This repository contains a Python project designed to explore and document the public-facing API endpoints of Capital One's DevExchange platform, specifically focusing on the Sandbox environment. The project has been refactored into a modular structure using `main.py` and a `config.ini` file for cleaner operation.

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

## Project Structure

The project now follows a modular structure:

```
.
├── main.py             # Main entry point for the application.
├── config.ini          # Configuration file for API credentials.
├── README.md           # This file.
├── requirements.txt    # Python dependencies.
└── modules/            # Directory for core logic modules.
    └── capone_discovery.py # Core API probing logic.
```

## Usage

1.  **Clone the repository:**
    ```bash
    git clone [REPO_URL]
    cd capital-one-api-discovery
    ```

2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Credentials:**
    Edit the `config.ini` file and replace the placeholders with your actual Capital One DevExchange credentials:

    ```ini
    [CapitalOneAPI]
    client_id = YOUR_CLIENT_ID
    client_secret = YOUR_CLIENT_SECRET
    ```

4.  **Run the discovery script:**
    ```bash
    python3 main.py
    ```

## Output

The script will attempt to:

1.  Load credentials from `config.ini`.
2.  Generate an OAuth 2.0 access token from the Sandbox environment.
3.  Probe known endpoints (currently the `/deposits/products/{productId}/search` endpoint) using the acquired token.
4.  Output a summary report to the console.
5.  Save a detailed JSON report of all probe attempts to `discovery_results.json`.

## Extending Discovery

The core probing logic is contained within `modules/capone_discovery.py`. To expand the discovery, modify the `KNOWN_ENDPOINTS` list within that file.
