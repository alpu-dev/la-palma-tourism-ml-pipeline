import json

from src.extraction import extract_data, load_to_duckdb

# Open the paths configuration file
with open("config/paths_config.json") as f:
    paths_config = json.load(f)

# Load the ISTAC configuration from a JSON file
with open("config/istac_config.json") as f:
    istac_config = json.load(f)

# Extract data using the provided configuration
istac_requests_data, istac_data_names = extract_data(istac_config)

# Load the extracted data into a duckdb
load_to_duckdb(istac_requests_data, db_path=f"{paths_config['raw_data_path']}istac.duckdb")