# Experiment 02: Quantum Double-Slit Simulation

## Objective

Demonstrate that the wave-particle transition in the double-slit experiment
crosses k* at a critical measurement strength m*.

## Methodology

1. Simulate double-slit interference with variable which-path measurement
2. Compute visibility and decoherence factor as functions of measurement strength
3. Identify the critical point where decoherence = k*
4. Verify that m* ≈ 0.735 as predicted

## Files

- `simulate_double_slit.py` - Core simulation
- `wave_particle_transition.py` - Transition analysis
- `photon_statistics.py` - Single-photon buildup simulation

## Running the Experiment

```bash
# Run main simulation
python simulate_double_slit.py

# Analyze transition
python wave_particle_transition.py

# Photon statistics
python photon_statistics.py
```

## Expected Results

The visibility curve should cross k* at m* ≈ 0.735, demonstrating that
the Mayo constant governs the wave-particle transition.
