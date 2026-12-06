import json

from auxfunctions import extract_data, load_to_duckdb

# Load the ISTAC configuration from a JSON file
with open("istac_config.json") as f:
    istac_config = json.load(f)

# Extract data using the provided configuration
istac_requests_data, istac_data_names = extract_data(istac_config)

# Load the extracted data into a duckdb
load_to_duckdb(istac_requests_data)