# Apparatus Specifications

## Recommended Equipment for k* Validation

### Single-Photon Source

**Options:**
1. **Spontaneous Parametric Down-Conversion (SPDC)**
   - BBO crystal
   - Pump: 405 nm diode laser
   - Expected pair rate: 10⁵-10⁶ pairs/second

2. **Attenuated Laser**
   - HeNe or diode laser
   - Neutral density filters
   - Mean photon number < 0.1

3. **Single-Photon Emitter**
   - NV center in diamond
   - Quantum dot
   - g²(0) < 0.5

### Double-Slit Assembly

**Specifications:**
- Slit width: 50-200 μm
- Slit separation: 200-500 μm
- Material: Chromium on glass
- Flatness: λ/10

### Variable Path Marking

**Options:**
1. **Polarization-based**
   - Quarter-wave plates at each slit
   - Controllable via rotation

2. **Which-way detector**
   - Weak measurement device
   - Variable coupling strength

3. **Quantum dot markers**
   - Excitation probability control

### Detection System

**Photon Counting:**
- SPAD (Single-Photon Avalanche Diode)
- Dark count: < 100 Hz
- Dead time: < 50 ns
- Detection efficiency: > 50%

**Position Resolution:**
- CCD or CMOS array
- Pixel size: < 10 μm
- Integration time: adjustable

### Data Acquisition

**Requirements:**
- Timestamp resolution: < 1 ns
- Data rate: > 10 MHz
- Storage: > 100 GB per run

**Software:**
- LabVIEW or Python control
- Real-time analysis capability
- Mayo Manifold integration

## Budget Estimates

### Basic Setup (~$10k)
- Attenuated laser source
- Commercial double-slit
- SPAD detector
- Basic optics

### Research-Grade Setup (~$100k)
- SPDC source with pump laser
- Custom slit fabrication
- Scanning detector system
- Full environmental control

### Publication-Quality Setup (~$500k+)
- Cryogenic single-photon emitter
- Nanofabricated slits
- Superconducting detectors
- Complete characterization suite

## Environmental Requirements

- Temperature stability: ±1°C
- Vibration isolation: < 1 μm
- Electromagnetic shielding
- Clean room (class 1000 or better for optics)

## Safety Considerations

- Laser safety (Class 3B minimum)
- Electrical safety for high-voltage detectors
- Cryogenic safety if applicable
