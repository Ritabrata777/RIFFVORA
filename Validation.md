# Engineering validation  /  RIFFVORA A1

## Recorded results

| Check | Result | Scope |
|---|---|---|
| KiCad 10.0.8 ERC | 0 errors, 0 warnings | ERC.txt, standard enabled checks |
| Pin comparison | 237 matches | Exported schematic XML terminal names checked against the design list, including panel parts. Excludes flags and deliberate open pins. |
| PCB DRC with refill, all track errors and schematic parity | 0 violations, 0 unconnected pads, 0 footprint errors | DRC.txt. No individual violations waived. Native reports list the standard inactive categories. |
| PCB geometry | 140 × 92 mm, 2 layers, two vias | Four 3.2 mm unplated holes, 194 component and wire holes, two plated via holes. |
| Numerical models | Completed | Drive feedback, tone attenuation, timing interpolation and external delay filters only. |
| Physical testing | Pending | No assembly, enclosure fit, current, listening, EMI, thermal, maximum input, repeat decay or production yield measurements. |

A graph check of all four states using the KiCad XML export verified input, return, bypass, unused input ground and LED contacts. All 200 drill coordinates and tool diameters matched the footprint and via list. The hardware switch must still be mapped with a continuity meter. A clean DRC does not establish supply integrity, audio quality or clock isolation.

## Model assumptions and results

Run model.py with Python 3 and NumPy to regenerate Model_results.txt and Frequency.csv. The diode calculation solves feedback current at 192 kHz with an ideal op amp and illustrative symmetric exponential diodes. It uses 2.5 nA saturation current and 45 mV effective slope voltage. Those are modeling inputs, not measured device data.

Drive.cir was also run with KiCad's ngspice 46 shared library. The test uses a generic single pole amplifier with gain 100000 and approximate 8 MHz unity gain frequency. It has no supply or saturation model. It drives the tone circuit at full brightness with an unloaded level wiper. See Drive_log.txt for commands, results and the missing optional spinit startup file warning. The deck includes its own diode model and both transient runs completed with 2501 data rows each. The second run changes the pot resistance to 0.01 Ω to represent the low stop.

| 1 kHz, 100 mV peak at BUF | Minimum gain | Maximum gain |
|---|---:|---:|
| Small signal V/V with diodes omitted | 2.98 | 98.88 |
| Numerical feedback solution, peak V | 0.295 | 0.501 |
| ngspice DRIVE relative to VB, peak V | 0.296 | 0.501 |

The tone calculation includes C13, R9, RV2, C14 and RV3 only. At 4 kHz the predicted response changes from about −16.85 dB at dark to −1.37 dB at bright. Downstream cable and amplifier loading will change this.

### PT2399

Rtotal in kΩ = 2.7 + 100r/(100 + r), where r is the resistance from RV4 terminal 1 to the wiper in kΩ. R19 limits the long end. Interpolation between entries in Princeton Table 1 gives these nominal times.

| TIME travel | Rtotal kΩ | Predicted ms |
|---:|---:|---:|
| 0% | 2.700 | 60.8 |
| 25% | 8.582 | 128.9 |
| 50% | 13.811 | 190.4 |
| 75% | 18.489 | 242.2 |
| 100% | 22.700 | 288.3 |

Even with R18 at −1%, minimum resistance is 2.673 kΩ. As a sensitivity example a pot measuring 20 to 30 kΩ instead of 25 kΩ moves the long end to approximately 19.37 to 25.78 kΩ with nominal fixed resistors. Timing depends on chip and actual pot taper. The estimates use published typical values and require measurement.

The external frequency calculation treats PRE to DAC as a unity magnitude path, omits the internal converter transfer, and assumes ideal filter amplifiers, both controls fully up and nominal components. At 1 kHz it gives a first pass magnitude of 0.458. Maximum calculated external loop magnitude across 10 Hz to 40 kHz is 0.784 (−2.11 dB). This is limited margin. The model cannot rule out self oscillation or overload from coincident repeats. If a sample grows at maximum REPEAT, stop the test, inspect feedback wiring and try 15 kΩ in R23 before repeating the sweep. Log any change as a new revision. No PT2399 silicon, quantization, aliasing or noise simulation is claimed.

## First article signoff

Record instrument, supply, build identifier, chip markings, measured values and pass or fail for every row. Targets below are engineering screens. Disconnect power before inserting parts. Start with no amplifier attached. Use an isolated current limited DC source, a scope with a short ground spring, DMM, audio generator and a high impedance load.

| Step | Test | Expected behaviour or action |
|---|---|---|
| 1 | Inspect unpowered | Confirm bands, electrolytics, pin 1, switch truth table and DC polarity. Check for solder bridges. No sustained short from DC, VP, VA or V5 to ground. Verify U3 pins 3 and 4 meet ground and pin 5 has no track. |
| 2 | Both bypassed without supply | Tip to tip should have contact resistance only. Neither tip should short to sleeve. FX1 and FX2 should be grounded. Check each activated switch routes its tip to its effect input and return to the next stage. |
| 3 | Fit U4 only with passives. Set 9 V, initial limit 30 mA, LEDs off | VP below 9 V by D1 drop. VA near VP and VB near VA/2 after settling. For a regulator load use 1 kΩ across V5 and ground. Expect 4.75 to 5.25 V. Remove temporary load after powering down. Stop on current limit, overheating or incorrect polarity. |
| 4 | Fit U1 and U2, then U3 in a separate power cycle. Limit 100 mA | Record current in all four modes. Investigate limiting or rapid heating. Check VA at pin 8 of both dual amplifiers, ground at 4, idle outputs near VB, U3 pin 1 at 5 V and pin 2 near 2.5 V. Check V5 ripple and VA ripple on the scope. |
| 5 | 100 mV peak sine through 10 kΩ, 1 kHz, 1 MΩ output load | Confirm BUF follows input. Sweep GAIN from minimum to maximum. Look for progressive rounding at DRIVE, symmetry and no rail sticking. Sweep TONE at 4 kHz and compare LEVEL from mute to maximum. Match perceived level to bypass. |
| 6 | Delay alone, MIX minimum | Verify clean dry output near unity at 1 kHz. Increase MIX and use isolated short bursts with REPEAT minimum. Wet amplitude should rise without losing the dry onset. |
| 7 | Record impulse spacing at each timing point | Compare against the table and actual pot resistance. Test repeated cold starts at each stop. Document timing error and any lockup. Avoid loading the VCO or routing a test wire from pin 5. |
| 8 | REPEAT sweep | Start quietly. At minimum expect a single main echo. At each time setting increase REPEAT to maximum, then remove input. Repeats should decay. Reject sustained growth, motorboating or a persistent tone. Repeat at full MIX. |
| 9 | Combined operation | Exercise all switches and LEDs while playing. Try strong chords, high gain, fast repeats and high output separately then together. Check U3 pin 15 and U2 pin 7 for unintended clipping. Reduce LEVEL to establish clean delay headroom. Document the largest clean burst. |
| 10 | Noise and stability | Terminate input through 10 kΩ. Compare 20 Hz to 20 kHz RMS noise and spectrum in all modes at matched level. Monitor clock bleed, hum, switch pops and hiss with case closed. Scope supply rails and audio outputs at full bandwidth for HF oscillation across control travel. |
| 11 | Output and thermal | Record DC on both returns and jack tip after settling. Investigate above 10 mV DC into 1 MΩ, audible clicks, abnormal gain loss or ringing with a real cable. Repeat under 100 kΩ load. Log current and U4 temperature after 30 minutes, inspect wire strain and verify lid clearance. |

A build remains a prototype until it passes these checks. Archive the measured results alongside this report.
