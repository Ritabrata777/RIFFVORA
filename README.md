# RIFFVORA | Distortion + Delay

RIFFVORA combines an analog soft clipping distortion stage and a PT2399 delay on a single through hole guitar pedal board. Two independent true bypass footswitches let you play either effect alone, stack distortion into delay, or pass the guitar straight through with power disconnected.

**Revision A1 · KiCad 10.0.8 · Prototype**

[Open the schematic](Circuit.pdf) · [Inspect the PCB](Layout.pdf) · [View the parts list](BOM.csv) · [Wire the pedal](Wiring.pdf) · [Review the test plan](Validation.md)

![KiCad render of the RIFFVORA board with distortion on the left, power in the centre and delay on the right](Board.png)

> **Build status**  
> KiCad reported zero ERC errors or warnings, zero DRC violations, zero unconnected pads and zero schematic parity issues. The clipping stage and selected filters have been simulated. No physical unit has been assembled or played. Enclosure fit, noise, headroom and repeat stability still need bench verification.

## Getting started

1. **Explore the design.** Extract the entire project ZIP and open [RIFFVORA.kicad_pro](RIFFVORA.kicad_pro) in KiCad 10. Keep [RIFFVORA.kicad_sym](RIFFVORA.kicad_sym) and [sym-lib-table](sym-lib-table) in the same directory. Install the standard KiCad footprint and 3D model libraries if you plan to edit or render the board.
2. **Plan the build.** Check the [82 electrical parts](BOM.csv) against the [package and pinout notes](References.md). The [assembly guide](Assembly.md) lists additional hardware, wire and optional sockets.
3. **Check the enclosure.** Print [Enclosure.pdf](Enclosure.pdf) at 100% and measure its 50 mm scale bar. The proposed case measures 180 × 140 × 66 mm. Confirm the switch, LED and jack cutouts against your actual hardware before drilling.
4. **Review fabrication files.** Check the [Gerbers and drills](Fabrication/) in a CAM viewer against the dimensions below. The separate fabrication ZIP contains only the files needed for bare board manufacture.
5. **Assemble and test.** Follow [Assembly.md](Assembly.md) and [Wiring.pdf](Wiring.pdf). Check the power rails before inserting the socketed ICs. Complete the [bench tests](Validation.md) before connecting an amplifier at playing volume.

## Power and connections

Use an **isolated, regulated 9 V DC supply with a 2.1 mm centre negative plug** and at least 150 mA available. This is a supply recommendation. Actual current draw has not been measured.

| Connection | Panel component | PCB termination |
|---|---|---|
| DC power | J13, insulated barrel jack | J1 pin 1 outer +9 V, pin 2 centre ground |
| Guitar input | J11, 6.35 mm mono jack on the left | Tip to FS1 A1, sleeve to J2 pin 2 |
| Amplifier output | J12, 6.35 mm mono jack on the right | Tip from FS2 B2, sleeve to J3 pin 2 |
| Status lights | D4 for distortion and D5 for delay | J4 pins 1 and 3 feed the anodes. Pin 2 returns the switch grounds. |

D1 provides reverse polarity protection only. Keep the positive outer barrel isolated from the case. Never connect mains AC to this board.

## Controls

The six knobs, jacks, LEDs and switches mount on the enclosure. J1 through J10 are solder pads for flying leads. For each pot, wire pad 1 to the counterclockwise end, pad 2 to the wiper and pad 3 to the clockwise end.

| Control | Part | Pads | Turning clockwise |
|---|---|---|---|
| GAIN | RV1, 500 kΩ audio | J5 | Increases clipping and sustain |
| TONE | RV2, 25 kΩ linear | J6 | Lets more treble through |
| LEVEL | RV3, 100 kΩ audio | J7 | Raises distortion output and the signal sent into delay when stacked |
| TIME | RV4, 25 kΩ linear | J8 | Lengthens the gap between echoes |
| REPEAT | RV5, 25 kΩ linear | J9 | Sends more of each echo back into the delay |
| MIX | RV6, 25 kΩ linear | J10 | Adds more echo while keeping the direct signal audible |

**First sound check.** Start with the amplifier quiet, GAIN and LEVEL low, TONE and TIME at noon, REPEAT at minimum and MIX about one third up. Match LEVEL to the bypass volume before increasing GAIN. For a short slapback, turn TIME toward minimum and leave REPEAT low.

### Switching

Each footswitch is one latching 3PDT. SW1 through SW3 are the three poles of FS1. SW4 through SW6 belong to FS2. Check the common contacts with a meter before soldering.

| FS1 distortion | FS2 delay | Signal heard at the output |
|---|---|---|
| Off | Off | Direct guitar, including with DC disconnected |
| On | Off | Buffered input, soft clipping, tone and passive level control |
| Off | On | Clean guitar with adjustable echoes and a buffered output |
| On | On | Distortion followed by delay |

The effect order is fixed. Bypassing delay cuts the audible repeats immediately. Reengaging it quickly can bring back audio still in memory. In distortion only mode, the passive level control drives the output cable. A short cable and high impedance amplifier input help preserve treble.

## PCB and fabrication

| Parameter | A1 specification |
|---|---|
| Finished outline | 140 × 92 mm at the Edge.Cuts centreline |
| Stack | Two layer FR4, 1.6 mm thick, 35 µm copper per side |
| Routing | 0.24 mm signal traces, 0.44 mm supply trunks, 0.20 mm minimum copper clearance |
| Plated holes | 196 total, including two 0.40 mm drill vias |
| Mounting | Four unplated 3.2 mm holes on a 130 × 82 mm pattern |
| Finish | Mask both sides, front silkscreen, blank back legend. Lead free HASL is suitable. |

The profile stroke adds 0.05 mm to the plotted bounding box. Use the profile centreline for the finished dimensions. Include both [plated](Fabrication/RIFFVORA-PTH.drl) and [unplated](Fabrication/RIFFVORA-NPTH.drl) drills. No solder paste stencil is required.

## Circuit design

**Drive.** R4 and R6 give about 1.1 MΩ at midband. C9 blocks DC and R5 with C10 reduces RF pickup. U1A isolates guitar pickups from U1B. The noninverting gain before limiting is 1 + Zf/Zg, where Zf is the series combination of R8 and the gain rheostat, shunted by C12, and Zg is R7 in series with C11. The 339 Hz leg corner reduces bass gain so low strings do not dominate. Antiparallel D2 and D3 progressively reduce feedback impedance on peaks. C12 limits high frequency gain. This is a symmetrical soft clipping design. Very hot pickups may still overload the 9 V stages.

**Tone.** C13 removes VB before the panel network. RV2 reduces its effective series resistance clockwise, brightening the low pass with C14. R9 sets the bright limit. With only RV3 loading the filter the approximate corner is 0.74 to 7.4 kHz. RV3 sets amplitude and R10 isolates the cable. The delay input loads this network slightly when engaged.

**Delay.** U2A buffers FX2. R15 attenuates the send into the first multiple feedback filter. R17/R15 gives approximately 0.455 midband magnitude before converter losses. U3 pins 9 to 12 use 82 nF integration capacitors. R20 to R22 and C26 to C27 filter the reconstructed wet path. Both external filters have nominal natural frequency 1/(2π × 10 kΩ × √(5.6 nF × 1 nF)) or 6.73 kHz. This intentionally trades top end for quieter repeats. The external filters do not determine the full chip bandwidth.

**Return.** C28 removes the wet DC offset. RV5 samples the wet output through C29 and R23 back into A. R17/R23 limits nominal low frequency feedback to about 0.77 before filtering. RV6 sends a separate sample via C30 and R24. R24 and R25 average wet and dry, and U2B provides gain two relative to VB. This yields near unity dry gain plus adjustable repeats. C31 isolates output DC. Both effect returns have pulldowns.

**Supply.** The centre terminal is ground. D1 passes the positive outer contact to VP and blocks reverse polarity. It does not protect against excessive voltage. U4 supplies only the delay IC. R1 and C5 isolate the op amp rail, R2 and R3 divide VA and C6 filters its midpoint. U3 REF is separately bypassed. C7, C8 and C20 are local 100 nF bypasses. The board uses ground pours on both layers with a direct short link between U3 pins 3 and 4. Pin 5 is deliberately unrouted. Lamp currents return separately through the panel harness.

### Delay timing

R18 sets the minimum timing resistance. R19 limits the maximum by shunting RV4. For a measured wiper resistance r in kΩ, the total resistance at U3 pin 6 is `2.7 + 100r / (100 + r)` kΩ. Interpolation from the [PT2399 datasheet](References.md) gives the following estimates.

| TIME travel | Minimum | 25% | 50% | 75% | Maximum |
|---|---:|---:|---:|---:|---:|
| Nominal delay | 61 ms | 129 ms | 190 ms | 242 ms | 288 ms |

The timing curve is nonlinear. Pot tolerance and differences between chips can shift these values.

## Verification and troubleshooting

| Symptom | First checks |
|---|---|
| Silent in bypass | Disconnect power and verify jack tip continuity through both switches. Check the A1 to B3 jumpers and the LINK wire. |
| Dry signal but no echo | Raise MIX, check U3 pin 1 for 5 V and pin 2 for about 2.5 V, then check J8 and J10 wiring. |
| Repeats grow without fading | Turn REPEAT down, lower LEVEL and check RV5, C29 and R23 against the schematic. Follow the stability test before using maximum feedback. |
| Whine or hum | Check the input sleeve chassis bond and keep TIME, power and LED leads away from the guitar input. |

The [ERC report](ERC.txt), [DRC report](DRC.txt) and [drill report](DrillReport.txt) record the A1 checks. The [validation report](Validation.md) describes the assumptions, results and physical tests still required.

To reproduce the reduced analysis, run `python model.py` from the project directory with Python 3 and NumPy installed. This regenerates [Model_results.txt](Model_results.txt) and [Frequency.csv](Frequency.csv). The [ngspice circuit](Drive.cir) and [run log](Drive_log.txt) cover the clipping stage. Neither model simulates the complete PT2399.

## Editing and releasing a revision

Edit [RIFFVORA.kicad_sch](RIFFVORA.kicad_sch) first, update [RIFFVORA.kicad_pcb](RIFFVORA.kicad_pcb) from the schematic, refill both ground zones and rerun ERC and DRC with schematic parity enabled. Regenerate the plots, drills, BOM and reports after a change. [SHA256.txt](SHA256.txt) records the distributed files so you can check that a build uses a matching set.
