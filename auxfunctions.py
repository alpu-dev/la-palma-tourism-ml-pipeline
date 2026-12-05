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