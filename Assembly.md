# Assembly guide  /  A1

## Materials outside the electrical BOM

Use a custom conductive case 180 × 140 × 66 mm with 2 mm walls, four 6 mm insulating M3 spacers and screws, six compatible 6 mm shaft knobs no larger than 20 mm across, LED retainers, insulating jack hardware, insulated 24 AWG flexible hookup wire, miniature shielded cable, heat shrink, ties and adhesive anchors. Two DIP8 and one DIP16 low profile sockets are optional for servicing. Check socket contact tails against 0.8 mm plated drills. Check capacitor lead diameter before buying. Avoid preformed wide pitch parts.

## Mechanical check

1. Print Enclosure.pdf at actual size. Measure the 50 mm bar. All coordinates use the upper left of the face as viewed by the guitarist, X right and Y down. The top edge faces away from the player. The left wall is guitar in and right wall is amp out. This choice keeps external leads short. If a pedalboard requires reversed jack positions, reroute with screened leads.
2. On the removable rear plate place PCB top left at (20,22) in the same front projection. The component side faces the controls. Align J1 to the top and J2 to the left. Hole offsets on the PCB are (5,5), (135,5), (135,87), (5,87). Mirror the template when working from the rear exterior. Use insulating hardware. Keep metal washers away from copper. Use flush or recessed fasteners under the box.
3. The clear cavity is 176 × 136 × 62 mm before ribs. Allow no ribs inside the board rectangle. At the stated position the PCB has 18 mm clear to each side wall, 20 mm to the top wall and 24 mm to the lower wall. For a 6 mm spacer and 1.6 mm board, the available height above the component surface is 54.4 mm. Reserve 19 mm for components, 30 mm for panel parts including bent lugs and 5.4 mm separation. Measure U4 and switch stacks. Keep socketed components within the same height limit.
4. The smallest pot spacing is 27 mm. With 20 mm knobs that leaves 7 mm. Footswitch centres are 84 mm apart and 32 mm from their LEDs. Reserve a 28 mm circular working envelope for each switch. Check the jack with a plug inserted, allowing up to 38 mm inward and 13 mm radial clearance at each side. Keep the LED hardware within 4 mm radius. Keep the DC jack and its lugs within 23 mm inward and 8 mm radius at X90. These are design envelopes, not measured vendor dimensions.
5. Fit paper or scrap test pieces first. Measure footswitch bushings, jack threads, insulating washers, pot locating tabs and LED retainers. The drawing gives switch and LED pilot locations with provisional diameters. Size the side holes to the actual jack and isolation hardware. Deburr and clean before electronics installation. Do not drill the PCB to adjust a fit.

## Population

1. Inspect the bare board and identify the square or rounded rectangular pad 1. Compare the parts with Layout.pdf page 2. Solder resistors and small diodes first. Keep D2 and D3 bands at the marked K ends. Their electrical polarity is opposite even though both bands face left. D1 band goes to VP.
2. Fit empty sockets, then film capacitors, then electrolytics. Match each positive lead to the plus mark. Position U4 with metal tab toward the J1 edge. Its ground pad has a solid connection to copper. Use adequate heat transfer and inspect the joint for proper wetting. Keep the tab clear of other conductors.
3. Leave U1, U2 and U3 out for the initial supply checks. If using no sockets, measure the unpopulated lands before fitting the ICs. Fit ICs with notches toward the top control row, power disconnected. Check all legs for folded pins. Clean flux, especially around PICK, DIN and the timing node.
4. Each J1 to J10 group is a wire termination. Strip only enough for the hole, lightly tin, feed from the component side and solder underneath. Keep insulation clear of the fillet. Restrain each bundle to the case and leave enough slack for the rear cover to lift. Insulate bare pot, jack and switch lugs.

## Harness continuity

Use Wiring.pdf together with the table. J11 to J13, RV1 to RV6, D4 to D5 and SW1 to SW6 are off board. Each group of three switch symbols is one physical 3PDT. Contact numbering is logical within each pole. Check with an ohmmeter instead of assuming orientation from lug shape.

| Group | Pad 1 | Pad 2 | Pad 3 |
|---|---|---|---|
| J1 | J13 outer +9 V | J13 centre ground | None |
| J2 | FS1 A2 | Input sleeve and FS1 A3 | FS1 B1 |
| J3 | FS2 A2 | Output sleeve and FS2 A3 | FS2 B1 |
| J4 | D4 anode | Both C1 switch contacts | D5 anode |
| J5 | GF | DRIVE | DRIVE |
| J6 | DARK | DARK | TONE |
| J7 | Ground | VOL | TONE |
| J8 | Ground | SPEED | SPEED |
| J9 | Ground | REPEAT | ECHO |
| J10 | Ground | MIX | ECHO |

For all pots connect board 1 to the counterclockwise terminal, 2 to the wiper and 3 to the clockwise terminal. At minimum rotation, terminal 1 must read nearly zero ohms to the wiper. The repeated nets intentionally strap the spare rheostat end. Route short paired GAIN and TIME leads separately from either audio input. Keep lamp and power wiring away from audio. Use shielded cable on long audio runs, grounding shields at the board end only if separate returns are present.

Connect J11 tip to FS1 A1. Jumper A1 to B3 on each switch. Join FS1 B2 to FS2 A1. FS2 B2 feeds J12 tip. Each LED cathode goes to its own C2. Leave both C3 contacts open. R30 and R31 are already on the PCB. The switch contact names C1, C2 and C3 here refer to pole C, not capacitors.

Identify the actual DC contacts with an unplugged dummy barrel plug inserted. Leave the switched lug insulated. Verify no continuity between the positive barrel and chassis. Bond the input sleeve to the case and isolate the output bushing with suitable shoulder washers. Confirm each sleeve has a wired ground. Finish the checks in Validation.md before closing the case.
