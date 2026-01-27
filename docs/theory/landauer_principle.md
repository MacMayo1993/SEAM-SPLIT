# Landauer's Principle and the Mayo Constant

## Landauer's Principle

Landauer's principle (1961) states that erasing information has an irreducible
thermodynamic cost:

$$E_{\text{min}} = k_B T \ln 2$$

where:
- $E_{\text{min}}$ is the minimum energy dissipated
- $k_B$ is Boltzmann's constant
- $T$ is temperature
- $\ln 2 \approx 0.693$

## From Erasure to Measurement

### Information Acquisition

Acquiring information is the logical reverse of erasure. By Landauer's principle,
acquiring one bit of information has an associated thermodynamic cost.

### Which-Path Information

In the double-slit experiment, acquiring which-path information requires:
1. Coupling the particle to a detector
2. The detector transitions from an undetermined to determined state
3. This state change has Landauer cost

### The Mayo Connection

The critical decoherence level where interference crosses k* can be understood as:

$$D^* = k^* = \frac{1}{2 \ln 2}$$

This is exactly the reciprocal of Landauer's coefficient 2 ln 2.

## Derivation

### Step 1: Information Content

One bit of which-path information has Shannon entropy:
$$H = 1 \text{ bit} = \ln 2 \text{ nats}$$

### Step 2: Partial Information

The "which-half" of a ℤ₂ measurement provides partial information:
$$H_{\text{partial}} = \frac{1}{2} \text{ bit} = \frac{\ln 2}{2} \text{ nats}$$

### Step 3: Normalized Cost

The normalized thermodynamic cost per nat of information:
$$k^* = \frac{1}{2 \ln 2}$$

## Experimental Implications

### Predicted Threshold

For any ℤ₂-symmetric measurement, decoherence should cross k* at:

$$m^* = -k^* \ln(1 - k^*) \approx 0.735$$

### Verification

This can be tested in:
- Double-slit with variable path detection
- Quantum eraser experiments
- Mach-Zehnder interferometry

## References

1. Landauer, R. (1961). IBM Journal of Research and Development.
2. Bennett, C. H. (1982). International Journal of Theoretical Physics.
