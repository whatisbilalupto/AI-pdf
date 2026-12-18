## API-610 Centrifugal Charge Pump P-402A/B Operating Manual

## Contents

|   1. | Hydraulic Design & Mechanical Specifications................3                                                                           |
|------|-----------------------------------------------------------------------------------------------------------------------------------------|
|   2. | Alarm Setpoints, Trip Interlocks & Seal Flush Matrix................................................................................. 4 |
|   3. | Overhaul Clearances, Bolt Torques & Alignment                                                                                           |

Tolerances...........................................................................5

## 1. Hydraulic Design &amp; Mechanical Specifications

Baseline nameplate ratings, metallurgical tolerances, and nozzle load limits for hydrocracker charge pumps P-402A and P-402B.

Units P-402A (primary) and P-402B (auto-standby) are horizontal, multi-stage, radially split BB5 barrel centrifugal pumps engineered per API 610 (12th Edition) for heavy vacuum gas oil service at elevated differential pressures.

Table 1: Table 1.1: Hydraulic Rating &amp; Process Fluid Design Envelope

| Parameter                  | Engineering Unit   | Operating Condition Case - Minimum Flow   | Operating Condition Case - Rated BEP   | Operating Condition Case - Max Runout   |
|----------------------------|--------------------|-------------------------------------------|----------------------------------------|-----------------------------------------|
| Volumetric Flow Rate       | m3/h               | 118.5 ± 2.0                               | 340.0 ± 3.5                            | 412.0 ± 4.0                             |
| Suction Pressure (Gauge)   | MPa(g)             | 1.42 ± 0.05                               | 1.35 ± 0.05                            | 1.28 ± 0.05                             |
| Discharge Pressure (Gauge) | MPa(g)             | 16.84 ± 0.12                              | 15.20 ± 0.10                           | 13.45 ± 0.10                            |
| Differential Head          | m                  | 1892 ± 14                                 | 1698 ± 12                              | 1492 ± 12                               |
| NPSHa / NPSH3 Margin       | m                  | 11.4 / 4.2                                | 10.8 / 5.9                             | 9.6 / 7.1                               |
| Pumping Fluid Temperature  | degC               | 268.0 ± 4.0                               | 282.5 ± 3.0                            | 295.0 ± 3.0                             |
| Fluid Dynamic Viscosity    | mPa.s              | 1.84                                      | 1.52                                   | 1.31                                    |
| Hydraulic Efficiency       | %                  | 58.4 ± 1.0                                | 81.7 ± 0.8                             | 76.2 ± 1.0                              |
| Shaft Brake Power          | kW                 | 892 ± 15                                  | 1642 ± 20                              | 1895 ± 25                               |
| Rotational Shaft Speed     | RPM                | 3578 ± 5                                  | 3572 ± 5                               | 3565 ± 5                                |

Table 2: Table 1.2: Allowable API-610 Nozzle Forces and Moments

| Nozzle Connection           | Force Limits (N) - Fx / Fy Max   | Force Limits (N) - Fz Vertical Max   | Moment Limits (N.m) - Mx / My Max   | Moment Limits (N.m) - Mz Torsional Max   |
|-----------------------------|----------------------------------|--------------------------------------|-------------------------------------|------------------------------------------|
| Suction DN250 ANSI 300      | 5340 ± 100                       | 6670 ± 120                           | 4610 ± 80                           | 3460 ± 70                                |
| Discharge DN150 ANSI 1500   | 3110 ± 60                        | 3890 ± 80                            | 2300 ± 50                           | 1730 ± 40                                |
| Warm-Up Bypass DN50         | 890 ± 20                         | 1110 ± 25                            | 470 ± 15                            | 350 ± 10                                 |
| Balance Drum Leak- Off DN40 | 620 ± 15                         | 780 ± 20                             | 310 ± 10                            | 240 ± 10                                 |

## 2. Alarm Setpoints, Trip Interlocks &amp; Seal Flush Matrix

Safety-instrumented trip thresholds, bearing temperature limits, and API Plan 23/53B mechanical seal flush parameters.

Exceeding any High-High (HH) or Low-Low (LL) trip threshold initiates a 2oo3 Safety Instrumented System (SIS) trip within 120 ms, isolates the motor breaker, and triggers autostart of standby unit P-402B.

Table 3: Table 2.1: Instrumentation Alarm &amp; SIS Trip Matrix

| Tag ID       | Measured Variable                 | Unit   | Threshold Configuration - Normal Range   | Threshold Configuration - DCS Alarm   | Threshold Configuration - SIS Trip (2oo3)   |
|--------------|-----------------------------------|--------|------------------------------------------|---------------------------------------|---------------------------------------------|
| PI-4021A/B/C | Suction Header Pressure           | MPa(g) | 1.25 - 1.55                              | 1.08 (L)                              | 0.92 (LL)                                   |
| FI-4022A/B/C | Minimum Flow Arc Valve Flow       | m3/h   | 125 - 410                                | 115.0 (L)                             | 98.5 (LL)                                   |
| TI-4025DE    | Drive-End Radial Bearing          | degC   | 58 - 74                                  | 92.0 (H)                              | 105.0 (HH)                                  |
| TI-4026NDE   | Non-Drive-End Thrust Active Pad   | degC   | 62 - 79                                  | 96.0 (H)                              | 110.0 (HH)                                  |
| VI-4027X/Y   | DE Shaft Proximity Vibration      | um p-p | 14 - 28                                  | 51.0 (H)                              | 76.0 (HH)                                   |
| VI-4028X/Y   | NDE Shaft Proximity Vibration     | um p-p | 12 - 26                                  | 51.0 (H)                              | 76.0 (HH)                                   |
| ZI-4029A/B   | Axial Rotor Displacement          | mm     | -0.12 to +0.12                           | ± 0.35 (H)                            | ± 0.55 (HH)                                 |
| PI-4031      | Plan 53B Barrier Bladder Pressure | MPa(g) | 1.85 - 2.05                              | 1.65 (L)                              | 1.50 (LL)                                   |
| TI-4032      | Plan 23 Seal Cooler Outlet Temp   | degC   | 42 - 54                                  | 68.0 (H)                              | 82.0 (HH)                                   |

<!-- image -->

## Warning:

Do NOT bypass interlock FI-4022 during cold oil circulation. Operating below 98.5 m3/h for longer than 45 seconds induces severe recirculation cavitation and balancedrum seizure.

Table 4: Table 2.2: API Plan 23/53B Mechanical Seal Flush &amp; Cooler Parameters

| Seal Subsystem Parameter   | Unit   |   Control Envelope - Design Target | Control Envelope - Operating Tol.   | Control Envelope - Deviation Action   |
|----------------------------|--------|------------------------------------|-------------------------------------|---------------------------------------|
| Plan 23 Pumping Ring Flow  | L/min  |                               18.5 | ± 2.0                               | Inspect throat bushing                |

| Seal Subsystem Parameter    | Unit   |   Control Envelope - Design Target | Control Envelope - Operating Tol.   | Control Envelope - Deviation Action   |
|-----------------------------|--------|------------------------------------|-------------------------------------|---------------------------------------|
| Cooling Water Inlet Temp    | degC   |                               29.0 | +4.0 / -5.0                         | Open TCV-4032 bypass                  |
| Plan 53B Nitrogen Precharge | MPa(g) |                               1.62 | ± 0.03                              | Recharge bladder                      |
| Primary Seal Face Leakage   | mL/h   |                                1.2 | Max 5.0                             | Schedule cartridge swap               |
| Barrier Fluid Glycol Conc.  | vol%   |                               40.0 | ± 2.5                               | Top-off ISO VG 32 fluid               |

## 3. Overhaul Clearances, Bolt Torques &amp; Alignment Tolerances

Precision machining tolerances, diametral wear-ring clearances, and hydraulic bolt tensioning values required for turnaround reassembly.

All internal rotor assembly dimensions must be inspected in a temperature-stabilized metrology bay at 20.0 ± 1.0 degC prior to cartridge insertion into the outer pressure barrel.

Table 5: Table 3.1: Rotor Running Clearances &amp; Maximum Wear Rejection Limits

| Component Interface                    |   As-Built Diametral (mm) - Design Nominal | As-Built Diametral (mm) - Machining Tol.   |   Inspection Disposition (mm) - API-610 Min |   Inspection Disposition (mm) - Max Wear Reject |
|----------------------------------------|--------------------------------------------|--------------------------------------------|---------------------------------------------|-------------------------------------------------|
| 1st Stage Impeller Eye Wear Ring       |                                      0.480 | +0.025 / -0.000                            |                                       0.455 |                                           0.960 |
| Stages 2-8 Impeller Hub Wear Rings     |                                      0.420 | +0.020 / -0.000                            |                                       0.400 |                                           0.840 |
| Interstage Center Bushing              |                                      0.360 | +0.020 / -0.000                            |                                       0.340 |                                           0.720 |
| Balance Drum / Throttle Bushing        |                                      0.320 | +0.015 / -0.000                            |                                       0.305 |                                           0.580 |
| DE / NDE Journal Bearing Oil Clearance |                                      0.165 | ± 0.012                                    |                                       0.150 |                                           0.230 |
| Tilting-Pad Thrust Axial Float         |                                      0.305 | ± 0.025                                    |                                       0.255 |                                           0.380 |
| Total Shaft TIR Runout (V-Block)       |                                      0.010 | Max 0.015                                  |                                       0.000 |                                           0.025 |

Table 6: Table 3.2: Fastener Torque &amp; Laser Shaft Alignment Acceptance Criteria

| Joint / Alignment Check       | Fastener / Method    | Target Value   | Tolerance   | Lubricant / Condition     |
|-------------------------------|----------------------|----------------|-------------|---------------------------|
| Main Barrel Cover Studs (16x) | M64x4 B7 / Hydraulic | 84.5 MPa       | ± 1.5 MPa   | Nickel Anti- Seize k=0.14 |
| Inner Casing Split-Line Bolts | M30x3.5 B16 / Torque | 1420 N.m       | ± 35 N.m    | Moly Paste k=0.12         |
| Coupling Hub Taper Draw       | Hydraulic Pull- Up   | 1.85 mm        | ± 0.05 mm   | Dry Degreased Taper       |
| Cold Laser Offset (Vertical)  | Dual-Beam Laser      | -0.18 mm       | ± 0.02 mm   | Thermal Growth Target     |
| Cold Laser Angularity         | Dual-Beam Laser      | 0.02 mm/100mm  | Max 0.04    | Hot Check at 282 degC     |

Table 7: Table 3.3: Commissioning Hydrotest &amp; API-610 Run-In Acceptance Criteria

| Verification Test            | Standard      | Acceptance Thresholds - Target Limit   | Acceptance Thresholds - Hold Duration   | Acceptance Thresholds - Pass Condition   |
|------------------------------|---------------|----------------------------------------|-----------------------------------------|------------------------------------------|
| Casing Hydrostatic Test      | API 610 8.3   | 26.25 MPa(g)                           | 30 min                                  | Zero weeping or distortion               |
| 4-Hour Mechanical Run Test   | API 610 8.3.4 | 3572 RPM                               | 240 min                                 | Bearing delta-T < 28 degC                |
| Unfiltered Bearing Velocity  | ISO 10816-7   | <= 2.3 mm/s RMS                        | Continuous                              | Zone A smooth spectrum                   |
| NPSH3 Cavitation Suppression | HI 14.6       | 5.9 m at BEP                           | 15 min                                  | Head drop <= 3.0%                        |