# Soil Disease Predictor

Predict soilborne plant-disease risk for a given crop from soil microbiome data
plus agronomic context (pH, moisture, NPK, geolocation, weather).

## Setup
```bash
mamba env create -f environment.yml
conda activate soil-disease
```

## Run the tests
```bash
pytest
```

## Project layout
- `data/`      raw / interim / processed data (gitignored)
- `notebooks/` exploration only
- `src/`       reusable code: data, features, models, utils
- `tests/`     pytest tests
