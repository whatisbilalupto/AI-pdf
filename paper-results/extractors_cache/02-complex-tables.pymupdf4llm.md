**API-610 Centrifugal Charge Pump P-402A/B Operating Manual** 

# **Contents** 

|**1. Hydraulic Design & Mechanical Specifications................3**|
|---|
|**2. Alarm Setpoints, Trip Interlocks & Seal Flush**<br>**Matrix................................................................................. 4**|
|**3. Overhaul Clearances, Bolt Torques & Alignment**<br>**Tolerances...........................................................................5**|



Meridian Refinery Rotating Equipment Manual REM-P402 | 1. Hydraulic Design & Mechanical Specifications | **3** 

## **1. Hydraulic Design & Mechanical Specifications** 

Baseline nameplate ratings, metallurgical tolerances, and nozzle load limits for hydrocracker charge pumps P-402A and P-402B. 

Units P-402A (primary) and P-402B (auto-standby) are horizontal, multi-stage, radially split BB5 barrel centrifugal pumps engineered per API 610 (12th Edition) for heavy vacuum gas oil service at elevated differential pressures. 

**Table 1: Table 1.1: Hydraulic Rating & Process Fluid Design Envelope** 

||**Eii**|**Opera**|**ting Conditio**|**n Case**|
|---|---|---|---|---|
|**Pt**|**ngneerng**||||
|**arameer**|**Unit**|**Minimum**<br>**Flow**|**Rated BEP**|**Max Runout**|
|Volumetric Flow Rate|m3/h|118.5 ± 2.0|340.0 ± 3.5|412.0 ± 4.0|
|Suction Pressure (Gauge)|MPa(g)|1.42 ± 0.05|1.35 ± 0.05|1.28 ± 0.05|
|Discharge Pressure (Gauge)|MPa(g)|16.84 ± 0.12|15.20 ± 0.10|13.45 ± 0.10|
|Differential Head|m|1892 ± 14|1698 ± 12|1492 ± 12|
|NPSHa / NPSH3 Margin|m|11.4 / 4.2|10.8 / 5.9|9.6 / 7.1|
|Pumping Fluid Temperature|degC|268.0 ± 4.0|282.5 ± 3.0|295.0 ± 3.0|
|Fluid Dynamic Viscosity|mPa.s|1.84|1.52|1.31|
|Hydraulic Efficiency|%|58.4 ± 1.0|81.7 ± 0.8|76.2 ± 1.0|
|Shaft Brake Power|kW|892 ± 15|1642 ± 20|1895 ± 25|
|Rotational Shaft Speed|RPM|3578 ± 5|3572 ± 5|3565 ± 5|



**Table 2: Table 1.2: Allowable API-610 Nozzle Forces and Moments** 

||**Force**|**Limits (N)**|**Moment L**|**imits (N.m)**|
|---|---|---|---|---|
|**Nozzle Connection**|**Fx / Fy Max**|**Fz Vertical**<br>**Max**|**Mx / My Max**|**Mz Torsional**<br>**Max**|
|Suction DN250<br>ANSI 300|5340 ± 100|6670 ± 120|4610 ± 80|3460 ± 70|
|Discharge DN150<br>ANSI 1500|3110 ± 60|3890 ± 80|2300 ± 50|1730 ± 40|
|Warm-Up Bypass<br>DN50|890 ± 20|1110 ± 25|470 ± 15|350 ± 10|
|Balance Drum Leak-<br>Off DN40|620 ± 15|780 ± 20|310 ± 10|240 ± 10|



Meridian Refinery Rotating Equipment Manual REM-P402 | 2. Alarm Setpoints, Trip Interlocks & Seal Flush Matrix | **4** 

## **2. Alarm Setpoints, Trip Interlocks & Seal Flush Matrix** 

Safety-instrumented trip thresholds, bearing temperature limits, and API Plan 23/53B mechanical seal flush parameters. 

Exceeding any High-High (HH) or Low-Low (LL) trip threshold initiates a 2oo3 Safety Instrumented System (SIS) trip within 120 ms, isolates the motor breaker, and triggers autostart of standby unit P-402B. 

**Table 3: Table 2.1: Instrumentation Alarm & SIS Trip Matrix** 

||||**Thres i**|**hold Config**|**iuration**|
|---|---|---|---|---|---|
|**Tag ID**|**Measured Variable**|**Unit**|**Normal**<br>**Range**|**DCS**<br>**Alarm**|**SIS Trip**<br>**(2oo3)**|
|PI-4021A/B/C|Suction Header<br>Pressure|MPa(g)|1.25 - 1.55|1.08 (L)|0.92 (LL)|
|FI-4022A/B/C|Minimum Flow Arc<br>Valve Flow|m3/h|125 - 410|115.0 (L)|98.5 (LL)|
|TI-4025DE|Drive-End Radial<br>Bearing|degC|58 - 74|92.0 (H)|105.0 (HH)|
|TI-4026NDE|Non-Drive-End Thrust<br>Active Pad|degC|62 - 79|96.0 (H)|110.0 (HH)|
|VI-4027X/Y|DE Shaft Proximity<br>Vibration|um p-p|14 - 28|51.0 (H)|76.0 (HH)|
|VI-4028X/Y|NDE Shaft Proximity<br>Vibration|um p-p|12 - 26|51.0 (H)|76.0 (HH)|
|ZI-4029A/B|Axial Rotor<br>Displacement|mm|-0.12 to<br>+0.12|± 0.35 (H)|± 0.55 (HH)|
|PI-4031|Plan 53B Barrier<br>Bladder Pressure|MPa(g)|1.85 - 2.05|1.65 (L)|1.50 (LL)|
|TI-4032|Plan 23 Seal Cooler<br>Outlet Temp|degC|42 - 54|68.0 (H)|82.0 (HH)|



### **Warning:** 

Do NOT bypass interlock `FI-4022` during cold oil circulation. Operating below 98.5 m3/h for longer than 45 seconds induces severe recirculation cavitation and balancedrum seizure. 

**Table 4: Table 2.2: API Plan 23/53B Mechanical Seal Flush & Cooler Parameters** 

|**Seal Subsystem**<br>**Parameter**|**Unit**|<br>**Design Target**|**Control Envel**<br>**Operating**<br>**Tol.**|**ope**<br>**Deviation**<br>**Action**|
|---|---|---|---|---|
|Plan 23 Pumping Ring<br>Flow|L/min|18.5|± 2.0|Inspect throat<br>bushing|



Meridian Refinery Rotating Equipment Manual REM-P402 | 3. Overhaul Clearances, Bolt Torques & Alignment 

Tolerances | **5** 

|**Seal Subsystem**<br>**Parameter**|**Unit**|<br>**Design Target**|**Control Envel**<br>**Operating**<br>**Tol.**|**ope**<br>**Deviation**<br>**Action**|
|---|---|---|---|---|
|Cooling Water Inlet Temp|degC|29.0|+4.0 / -5.0|Open TCV-4032<br>bypass|
|Plan 53B Nitrogen<br>Precharge|MPa(g)|1.62|± 0.03|Recharge<br>bladder|
|Primary Seal Face<br>Leakage|mL/h|1.2|Max 5.0|Schedule<br>cartridge swap|
|Barrier Fluid Glycol<br>Conc.|vol%|40.0|± 2.5|Top-off ISO VG<br>32 fluid|



## **3. Overhaul Clearances, Bolt Torques & Alignment Tolerances** 

Precision machining tolerances, diametral wear-ring clearances, and hydraulic bolt tensioning values required for turnaround reassembly. 

All internal rotor assembly dimensions must be inspected in a temperature-stabilized metrology bay at 20.0 ± 1.0 degC prior to cartridge insertion into the outer pressure barrel. 

**Table 5: Table 3.1: Rotor Running Clearances & Maximum Wear Rejection Limits** 

||**As-Built D**|**iametral (mm)**|**Inspection Di**|**sposition (mm)**|
|---|---|---|---|---|
|**Component Interface**|**Design**<br>**Nominal**|**Machining**<br>**Tol.**|**API-610 Min**|**Max Wear**<br>**Reject**|
|1st Stage Impeller Eye<br>Wear Ring|0.480|+0.025 /<br>-0.000|0.455|0.960|
|Stages 2-8 Impeller Hub<br>Wear Rings|0.420|+0.020 /<br>-0.000|0.400|0.840|
|Interstage Center<br>Bushing|0.360|+0.020 /<br>-0.000|0.340|0.720|
|Balance Drum / Throttle<br>Bushing|0.320|+0.015 /<br>-0.000|0.305|0.580|
|DE / NDE Journal<br>Bearing Oil Clearance|0.165|± 0.012|0.150|0.230|
|Tilting-Pad Thrust Axial<br>Float|0.305|± 0.025|0.255|0.380|
|Total Shaft TIR Runout<br>(V-Block)|0.010|Max 0.015|0.000|0.025|



Meridian Refinery Rotating Equipment Manual REM-P402 | 3. Overhaul Clearances, Bolt Torques & Alignment Tolerances | **6** 

**Table 6: Table 3.2: Fastener Torque & Laser Shaft Alignment Acceptance Criteria** 

|**Joint / Alignment**<br>**Check**|**Fastener /**<br>**Method**|**Target**<br>**Value**|**Tolerance**|**Lubricant /**<br>**Condition**|
|---|---|---|---|---|
|Main Barrel Cover Studs<br>(16x)|M64x4 B7 /<br>Hydraulic|84.5 MPa|± 1.5 MPa|Nickel Anti-<br>Seize k=0.14|
|Inner Casing Split-Line<br>Bolts|M30x3.5 B16 /<br>Torque|1420 N.m|± 35 N.m|Moly Paste<br>k=0.12|
|Coupling Hub Taper<br>Draw|Hydraulic Pull-<br>Up|1.85 mm|± 0.05 mm|Dry Degreased<br>Taper|
|Cold Laser Offset<br>(Vertical)|Dual-Beam<br>Laser|-0.18 mm|± 0.02 mm|Thermal Growth<br>Target|
|Cold Laser Angularity|Dual-Beam<br>Laser|0.02<br>mm/100mm|Max 0.04|Hot Check at<br>282 degC|



**Table 7: Table 3.3: Commissioning Hydrotest & API-610 Run-In Acceptance Criteria** 

|**i**||**Ac**|**ceptance Thr**|**esholds**|
|---|---|---|---|---|
|**Verification Test**|**Standard**|**Target Limit**|**Hold**<br>**Duration**|**Pass Condition**|
|Casing Hydrostatic Test|API 610 8.3|26.25 MPa(g)|30 min|Zero weeping or<br>distortion|
|4-Hour Mechanical Run<br>Test|API 610 8.3.4|3572 RPM|240 min|Bearing delta-T <<br>28 degC|
|Unfiltered Bearing<br>Velocity|ISO 10816-7|<= 2.3 mm/s<br>RMS|Continuous|Zone A smooth<br>spectrum|
|NPSH3 Cavitation<br>Suppression|HI 14.6|5.9 m at BEP|15 min|Head drop <=<br>3.0%|



