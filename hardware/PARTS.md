# Pellet grill monitor hardware and suppliers

This list is based on the latest owner-supplied DipTrace PCB revision (pellet-grill-monitor(3).dipxml) and the four inputs expected by the collector. Component Value fields in that layout identify several supplier parts; other footprints still need exact purchasing choices. The board remains a prototype without an independent electrical or assembled-build verification.

## Sensor and GPIO map

| Board connection | Software use | Suggested part |
| --- | --- | --- |
| ADS1115 A0 | Grill temperature | ThermoWorks TX-1003X-AP air probe |
| ADS1115 A1 | Food probe 1 | ThermoWorks TX-1004X-SP penetration probe |
| ADS1115 A2 | Food probe 2 | ThermoWorks TX-1004X-SP penetration probe |
| ADS1115 A3 | Hopper level | Olimex SNS-GP2Y0A21YK0F distance sensor |
| Pi GPIO17 / header 11 | Red LED | Common-cathode RGB LED |
| Pi GPIO27 / header 13 | Green LED | Common-cathode RGB LED |
| Pi GPIO22 / header 15 | Blue LED | Common-cathode RGB LED |

The latest DipTrace LED footprint labels its pads **1 Blue, 2 Green, 3 Common Cathode, 4 Red**. Viewed from the **top/component side with the flat edge of the LED outline on the left**, the physical pads run **Red – Common Cathode – Green – Blue** left to right. The footprint numbers run right to left in that view; flipping the board reverses the apparent order again. SparkFun's COM-00105 is common cathode and shows the same physical color sequence in its wiring guidance, but confirm the actual LED's flat/longest lead and mechanical lead spacing before soldering. The [LEDSupply RGB part](https://www.ledsupply.com/leds/5mm-rgb-common-anode) is **common anode** and is incompatible with this PCB and its active-high software.

The software expects the **single ADS1115** at I²C address `0x49`; that same ADC reads three temperature probes and the analog pellet distance sensor. The pellet sensor itself has no I²C address. The original board layout ties the module's address input high and supplies the module from 5 V; confirm its jumper, supply, and I²C voltage behavior. For a **future assembled PCB with the bare chip**, see the [onboard ADS1115 wiring and parts plan](ADS1115_ONBOARD.md), which defaults to 0x49 but offers a 0x48 assembly option.

## PCB fabrication

[View the shared PCB on OSH Park](https://oshpark.com/shared_projects/Cw0KDfW4). This order link was supplied by the project owner. This is the owner's latest shared project link, supplied after the separate RGB resistor revision. The exact OSH Park revision could not be independently matched to the DipTrace attachment; confirm the module footprint, pinout, and the electrical checks below before ordering or assembling a board.

## Parts and supplier links

| Item | Qty | Supplier | Notes |
| --- | ---: | --- | --- |
| Raspberry Pi Zero 2 W, SC0721 | 1 | [DigiKey](https://www.digikey.com/en/products/detail/raspberry-pi/SC0721/24627135) | Use a suitable header for the board. |
| ADS1115 16-bit, four-channel module, Makerfabs MSO1115AD | 1 | [Makerfabs](https://www.makerfabs.com/4-channel-a-d-module-ads1115.html) | The revised DipTrace layout identifies Makerfabs SKU MSO1115AD on a ten-pin single-row header. Verify the module's dimensions, header order, supply, and I²C voltage before assembly. |
| 5 mm clear common-cathode RGB LED, COM-00105 | 1 | [SparkFun](https://www.sparkfun.com/led-rgb-clear-common-cathode.html) | Preferred documented candidate: check body/lead spacing, flat orientation and actual colors before soldering. The older [OWOFYDR Amazon listing](https://www.amazon.com/dp/B09BHV92WD) is an alternate candidate without a verified pinout. |
| ThermoWorks TX-1003X-AP high-temperature air probe | 1 | [ThermoWorks](https://www.thermoworks.com/products/tx-1003x-ap) | Grill temperature, A0. |
| ThermoWorks TX-1004X-SP penetration probe | 2 | [ThermoWorks](https://www.thermoworks.com/products/tx-1004x-sp) | Food temperatures, A1 and A2. |
| Olimex SNS-GP2Y0A21YK0F distance sensor | 1 | [DigiKey](https://www.digikey.com/en/products/detail/olimex-ltd/SNS-GP2Y0A21YK0F/21662340) | Hopper level, A3; calibrate empty and full after installation. |
| 5 V, 2 A, center-positive 5.5 × 2.1 mm barrel supply | 1 | [SparkFun](https://www.sparkfun.com/wall-adapter-power-supply-5vdc-2a-barrel-jack.html) | SparkFun notes that voltage can fall to 4.5 V near the full 2 A load; measure voltage at the Pi under load. |
| 5.5 × 2.1 mm panel-mount barrel socket | 1 | [Amazon example](https://www.amazon.com/dp/B083W2YGXF) | Confirm polarity, current rating, and fit. |
| 2.5 mm mono panel-mount jack | 3 | [ACE4Parts](https://ace4parts.com/collections/2-5mm-connector/products/mono-2-conductor-2-5mm-snap-in-type) | For the three ThermoWorks probe connections; confirm mechanical fit and tip/sleeve contacts. |
| Right-angle 3.5 mm stereo pigtail | Optional | [Adafruit](https://www.adafruit.com/product/1700) or [Amazon example](https://www.amazon.com/dp/B0GR94SSRJ) | Listed as a wiring accessory only; it is **not** a direct mate for the probes' 2.5 mm jacks. Check the intended use before ordering. |
| JST PH 2.0 mm top-entry 2-position PCB header, B2B-PH-K-S | 4 | [JST PH datasheet](https://www.jst-mfg.com/product/pdf/eng/ePH.pdf) | DipTrace footprints at 5 V and A0–A2; mating housings and crimp contacts are separate. |
| JST PH 2.0 mm top-entry 3-position PCB header, B3B-PH-K-S | 1 | [JST PH datasheet](https://www.jst-mfg.com/product/pdf/eng/ePH.pdf) | DipTrace footprint at A3 pellet sensor; confirm cable wiring. |
| 0805 resistor, 100 kΩ | 3 | Choose an 0805 supplier | R1–R3 probe-divider positions in the DipTrace layout. |
| 0805 resistor, 330 Ω | 1 | Choose an 0805 supplier | R5, red LED channel. |
| 0805 resistor, 150 Ω | 2 | Choose an 0805 supplier | R6 green and R7 blue; verify brightness and current with the chosen LED. |

The newest DipTrace layout contains three 100 kΩ 0805 probe-divider resistors (R1–R3) and three 0805 LED resistors: **R5 = 330 Ω red, R6 = 150 Ω green, R7 = 150 Ω blue**. R4, the former shared 470 Ω cathode resistor, is no longer placed. The JST PH PCB header footprints are listed above; select matching housings and crimp contacts separately, and verify lead orientation and fit before purchasing.

## Before fabricating the PCB

1. The layout feeds the Makerfabs ADC module from **5 V** and runs SDA/SCL directly to the Pi's **3.3 V GPIO**. Check the module schematic or measure its I²C idle voltage. If the module pulls I²C up to 5 V, revise the board to power it safely from 3.3 V with compatible sensor signals, or add proper bidirectional level shifting. An ADS1115 board from another supplier may also have a different footprint.
2. The newest layout routes GPIO17 through R5 (330 Ω) to red, GPIO27 through R6 (150 Ω) to green, and GPIO22 through R7 (150 Ω) to blue. The common cathode joins the ground net directly. Physical Pi pin 9 is unused; Pi ground pins 6, 14, 20, 25, 30, 34, and 39 connect to the ground net. SparkFun lists typical forward voltages of 2.0 V red and 3.2 V for both green and blue for COM-00105. The separate OWOFYDR chart lists red 2.0–2.2 V and green/blue 3.0–3.2 V at 20 mA. These resistor values are test starting points, not verified production values. Measure actual current and brightness with the purchased LED; green and blue have little headroom on 3.3 V GPIO. Never apply 5 V to Pi GPIO.
3. Confirm the Pi power input path, connector polarity, regulator/rail voltage, and grounding on the actual board. Verify every sensor's output is within the ADC's powered input range.
4. The software's thermistor and pellet conversions reflect the original installation. Verify measured temperatures against a trusted thermometer and calibrate the hopper after assembly.

See [assembly and first power-up](ASSEMBLY.md) for the build sequence and [installation and wiring](../docs/INSTALL.md) for the software configuration. ThermoWorks describes its probes for its own instruments; using them with this custom monitor depends on the project's divider and calibration, not manufacturer support.
