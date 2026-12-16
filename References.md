# RIFFVORA A1 component register

Each entry links to a manufacturer document or a supplier record. The BOM gives the exact reference and value. Supplier listings establish sourcing options only. Stock, tolerances and lead forming must be confirmed at order time.

* [Vishay MRS25 1%](https://www.vishay.com/docs/28724/mrs16m25.pdf) | Metal film resistor
* [TI OPA2134PA](https://www.ti.com/lit/ds/symlink/opa2134.pdf) | Dual audio FET op amp
* [Princeton Technology PT2399](https://aionfx.com/app/files/datasheets/princeton-pt2399.pdf) | Echo processor
* [ST L7805CV](https://www.st.com/resource/en/datasheet/l78.pdf) | 5 V regulator
* [Vishay 1N5817](https://www.vishay.com/docs/88525/1n5817.pdf) | Schottky protection
* [Vishay 1N4148](https://www.vishay.com/docs/81857/1n4148.pdf) | Silicon clipper
* [Kingbright WP710A10ID](https://www.digikey.com/en/products/detail/kingbright/WP710A10ID/2769809) | Status LED
* [Panasonic EEU-FR1E470](https://www.win-source.net/products/detail/panasonic/eeu-fr1e470.html) | Polar electrolytic 25 V straight leads
* [WIMA FKP2D001001D00JSSD](https://www.digikey.com/en/products/detail/wima/FKP2D001001D00JSSD/19251414) | Nonpolar film capacitor
* [WIMA FKP2D011001D00JSSD](https://www.digikey.com/en/products/detail/wima/FKP2D011001D00JSSD/19250909) | Nonpolar film capacitor
* [KEMET R82EC1560DQ50J](https://www.ozdisan.com/en/p/film-capacitors-179/kemet-r82ec1560dq50j-5499) | Nonpolar film capacitor
* [JFJ12A103J050000A](https://www.taydaelectronics.com/10nf-0-01uf-100v-5-polyester-film-box-type-capacitor-jfj.html) | Nonpolar film capacitor
* [Arcotronics / Tayda A-279](https://www.taydaelectronics.com/82nf-0-082uf-100v-5-polyester-film-box-type-capacitor.html) | Nonpolar film capacitor
* [WIMA MKS2D031001A00KA00](https://www.digikey.com/en/products/detail/wima/MKS2D031001A00KA00/19177639) | Nonpolar film capacitor
* [WIMA MKS2C033301C00KSSD](https://in.rsdelivers.com/product/wima/mks2c033301c00kssd/wima-mks2-film-capacitor-330-nf-40v-ac-63-v-dc/1082413) | Nonpolar film capacitor
* [WIMA MKS2B041001C00KSSD](https://www.digikey.com/en/products/detail/taw-electronics-inc/MKS2B041001C00KSSD/16692706) | Nonpolar film capacitor
* [Alpha RV16AF-10-17K-B25K](https://www.taydaelectronics.com/potentiometer-variable-resistors/rotary-potentiometer/linear/25k-ohm-linear-taper-potentiometer-spline-shaft-solder-lugs-3616-1.html) | Linear pot
* [Tayda A-1914](https://www.taydaelectronics.com/500k-ohm-logarithmic-taper-potentiometer-with-solder-lugs.html) | Log pot
* [Tayda A-1956](https://www.taydaelectronics.com/100k-ohm-logarithmic-taper-potentiometer-with-solder-lugs.html) | Log pot
* [Switchcraft 11](https://www.switchcraft.com/1-4-mono-2-conductor-jack-w-nut-and-washer-open-circuit/11/) | Mono phone jack
* [Tayda A-2237](https://www.taydaelectronics.com/datasheets/files/A-2237-1.pdf) | Insulated centre negative DC jack
* [PIC / Tayda A-331](https://www.taydaelectronics.com/datasheets/files/A-331-1.pdf) | Latching footswitch

## Circuit and procurement checks

* [Princeton product page](https://www.princeton.com.tw/en-us/Products/Multi-Media-Audio/Echo-Processor/EP-PT2399) and the linked register PDF, revision 1.6, pages 2 to 4. Table 1 is the timing basis. Use DIP, not PT2399S.
* [PT2399 DIP stocking example](https://www.taydaelectronics.com/ic-integrated-circuits/pt2399-2399-echo-audio-processor-guitar-ic.html) and [OPA2134PA sourcing](https://www.digikey.com/en/products/detail/texas-instruments/OPA2134PA/254686).
* [ElectroSmash analysis](https://electrosmash.mas-effects.com/pt2399-analysis) covers startup margin, reference and converter filtering.
* [WIMA catalogue](https://www.wima.de/wp-content/uploads/media/WIMA_Main_Catalogue_2026.pdf) for film case selection.
* [DC jack details](https://www.taydaelectronics.com/dc-power-jack-2-1mm-enclosed-frame-with-switch.html) and [footswitch details](https://www.taydaelectronics.com/3pdt-stomp-foot-pedal-switch.html).
* Symbols and footprints are from installed KiCad 10.0.8. The project OPA2134 symbol flattens the original LM2904 graphical inheritance and retains the OPA2134 properties. KiCad library content is covered by [KiCad library terms](https://www.kicad.org/libraries/license/).

## Package audit

| Package | Fit and orientation |
|---|---|
| U1 and U2 | PDIP8, row spacing 7.62 mm, 2.54 mm pitch. Pins 1,2,3 are A output, minus, plus. Pin 4 is ground. Pins 5,6,7 are B plus, minus, output. Pin 8 is VA. |
| U3 | DIP16 with same pitch and row spacing. 1 V5, 2 REF, 3 and 4 ground, 5 open, 6 VCO, 7 and 8 bypass, 9 to 12 converter, 13 and 14 reconstruction, 15 and 16 send. |
| U4 | Vertical TO220, pin pitch 2.54 mm, drill 1.10 mm. With lettering facing you and legs down, 1 input, 2 ground, 3 output. Tab is ground. |
| D1, D2 and D3 | DO41 at 10.16 mm and DO35 at 7.62 mm respectively. Cathode is pad 1. |
| R1 to R31 | DIN0207 at 10.16 mm, drill 0.80 mm. Use straight axial leads and form bends beyond body. |
| Film capacitors | Common 5 mm pitch, 7.2 by 5 mm body allowance, drill 0.75 mm. Narrower cases fit. Use straight leads. |
| C1, C4, C5, C6, C21 | 5 mm diameter, 2 mm pitch. Positive pad 1. Avoid the 5 mm formed lead variant. |
| J1 to J10 | KiCad solder wire patterns, pitch 4.2 mm, drill 0.85 mm. Use insulated 24 AWG stranded leads with tinned conductor below 0.75 mm. No plug headers. |

Panel hardware uses leads and has no assumed PCB land pattern. The catalog data do not replace a first article fit check. No discrete transistors are used.

