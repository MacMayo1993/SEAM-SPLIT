# Experiment 01: Information Theory Validation

## Objective

Validate that the symmetric energy α₊ at optimal seam positions clusters near k* ≈ 0.721.

## Methodology

1. Generate synthetic time series with known regime boundaries
2. Apply MDL-based seam detection
3. Compute α₊ at detected seams
4. Statistical analysis of α₊ distribution

## Files

- `generate_datasets.py` - Create synthetic data with various signal types
- `run_validation.py` - Main validation pipeline
- `analyze_results.py` - Statistical analysis and visualization
- `config.yaml` - Experiment parameters

## Running the Experiment

```bash
# Generate datasets
python generate_datasets.py

# Run validation
python run_validation.py

# Analyze results
python analyze_results.py
```

## Expected Results

The α₊ distribution should show a peak near k* = 0.721347, with the 95% CI
including k* for a sufficiently large sample.
