# Tourism Employment Forecasting – La Palma

End-to-end pipeline to predict tourism employment in La Palma: ingests six ISTAC sources, cleans and transforms them, trains predictive models, and serves the best through FastAPI.
 
## Data sources ([ISTAC](https://www3.gobiernodecanarias.org/istac/))
 
1. Social Security affiliations in tourism activities (target variable)
2. Overnight stays, travellers and average stay by nationality
3. Tourists by place of residence
4. Airport passengers by origin
5. Cruise passengers by origin
6. Tourist spending by category
Data is downloaded with [`istacpy`](https://pypi.org/project/istacpy/) and the ISTAC REST API.
 
## Project structure
 
| Notebook | Description |
|---|---|
| `DataExtraction` | Downloads raw data from ISTAC and saves it as pickles |
| `DataCleaning` | Cleans, aggregates and merges all sources (2012–2025) |
| `AED` | Exploratory analysis, STL decomposition, correlations, clustering |
| `Modelization` | SARIMA, SARIMAX, Prophet and ElasticNet (+ SHAP) |
| `Productivization` | FastAPI app that serves the trained model |

## Notes
 
- Trained models are stored in `Models/` (`.pkl`).
- This project was developed as a Master's thesis in Data Science, Big Data and AI.
 
