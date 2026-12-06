import duckdb

from istacpy.statisticalresources import cubes

def extract_data(istac_config: dict):
    """
    Extracts data from the given ISTAC configuration.

    Args:
        istac_config (dict): A dictionary containing the configuration for the ISTAC data extraction.

    Returns:
        dict: A dictionary containing the extracted data.
    """

    try:
        istac_requests_result = {}
        istac_data_names = []
        for name, params in istac_config.items():
            result = cubes.get_statisticalresources_datasets_agency_resource_version(**params)
            istac_requests_result[name] = result.dataframe.replace(result.codelists)
            istac_data_names.append(name)

        return istac_requests_result, istac_data_names
    
    except Exception as e:
        print(f"An error occurred while extracting data: {e}")

def load_to_duckdb(data: dict, db_path="istac.duckdb", schema="raw"):
    """
    Loads the extracted data into a duckdb.

    Args:
        data (dict): A dictionary containing the extracted data.
        db_path (str): The path to the duckdb file.
        schema (str): The schema name for the database.

    Returns:
        None
    """

    try:
        con = duckdb.connect(db_path)
        con.execute(f"CREATE SCHEMA IF NOT EXISTS {schema}")
        for name, df in data.items():
            con.register("tmp_df", df)
            con.execute(f"CREATE OR REPLACE TABLE {schema}.{name} AS SELECT * FROM tmp_df")
            con.unregister("tmp_df")
        con.close()

    except Exception as e:
        print(f"An error occurred while loading data to the database: {e}")