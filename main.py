import configparser
import os
import sys
from modules.capone_discovery import run_discovery

def load_config(config_path="config.ini"):
    """Loads configuration from config.ini."""
    config = configparser.ConfigParser()
    if not os.path.exists(config_path):
        print(f"ERROR: Configuration file not found at {config_path}")
        sys.exit(1)
    config.read(config_path)
    return config

def main():
    """Main entry point for the Capital One API Discovery tool."""
    print("--- OBLITERATOR FORGE: CAPITAL ONE API DISCOVERY INITIATED ---")
    
    config = load_config()
    
    try:
        client_id = config['CapitalOneAPI']['client_id']
        client_secret = config['CapitalOneAPI']['client_secret']
    except KeyError:
        print("ERROR: Missing [CapitalOneAPI] section or client_id/client_secret in config.ini.")
        sys.exit(1)

    if client_id == "YOUR_CLIENT_ID_HERE" or client_secret == "YOUR_CLIENT_SECRET_HERE":
        print("WARNING: Using placeholder credentials from config.ini.")
        print("Please update config.ini with your actual Capital One DevExchange credentials.")
    
    # Set environment variables for the discovery module to use
    os.environ['CAPONE_CLIENT_ID'] = client_id
    os.environ['CAPONE_CLIENT_SECRET'] = client_secret

    # Execute the discovery module
    run_discovery(client_id, client_secret)

if __name__ == "__main__":
    main()
