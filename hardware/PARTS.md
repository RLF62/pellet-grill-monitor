# Pellet grill monitor hardware and suppliers

This list corresponds to Rick's DipTrace PCB layout and the four inputs expected by the current collector. The board design is a prototype and has not been electrically verified for fabrication. The original DipTrace file is retained with the project owner; this page records its parts and the checks needed before publishing fabrication files.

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

The revised DipTrace footprint labels the LED leads **1 Red, 2 Common Cathode, 3 Green, 4 Blue**. These are the footprint's labels, not a guarantee of the order seen when viewing the loose LED or the back of the PCB. The row reverses when viewed from the opposite side. Confirm the actual LED's cathode and each color lead with its datasheet or a current-limited diode test before soldering; a different manufacturer's four-lead RGB LED can use a different order.

The software expects the ADS1115 at I²C address `0x49`. The original board layout connects its address pin to 5 V. Confirm the selected module's address jumper and supply behavior.

## PCB fabrication

[View the shared PCB on OSH Park](https://oshpark.com/shared_projects/NHjGORK5). This order link was supplied by the project owner. This is the owner's revised shared project after changing the ADC module. The exact OSH Park revision could not be independently matched to the DipTrace attachment; confirm the module footprint, pinout, and the electrical checks below before ordering or assembling a board.

## Parts and supplier links

| Item | Qty | Supplier | Notes |
| --- | ---: | --- | --- |
| Raspberry Pi Zero 2 W, SC0721 | 1 | [DigiKey](https://www.digikey.com/en/products/detail/raspberry-pi/SC0721/24627135) | Use a suitable header for the board. |
| ADS1115 16-bit, four-channel module, Makerfabs MSO1115AD | 1 | [Makerfabs](https://www.makerfabs.com/4-channel-a-d-module-ads1115.html) | The revised DipTrace layout identifies Makerfabs SKU MSO1115AD on a ten-pin single-row header. Verify the module's dimensions, header order, supply, and I²C voltage before assembly. |
| 5 mm through-hole common-cathode RGB LED, OWOFYDR (candidate) | 1 | [Amazon](https://www.amazon.com/dp/B09BHV92WD) | Confirm common cathode and color lead order against the DipTrace footprint before fitting; the listing alone does not establish an exact pinout. |
| ThermoWorks TX-1003X-AP high-temperature air probe | 1 | [ThermoWorks](https://www.thermoworks.com/products/tx-1003x-ap) | Grill temperature, A0. |
| ThermoWorks TX-1004X-SP penetration probe | 2 | [ThermoWorks](https://www.thermoworks.com/products/tx-1004x-sp) | Food temperatures, A1 and A2. |
| Olimex SNS-GP2Y0A21YK0F distance sensor | 1 | [DigiKey](https://www.digikey.com/en/products/detail/olimex-ltd/SNS-GP2Y0A21YK0F/21662340) | Hopper level, A3; calibrate empty and full after installation. |
| 5 V, 2 A, center-positive 5.5 × 2.1 mm barrel supply | 1 | [SparkFun](https://www.sparkfun.com/wall-adapter-power-supply-5vdc-2a-barrel-jack.html) | SparkFun notes that voltage can fall to 4.5 V near the full 2 A load; measure voltage at the Pi under load. |
| 5.5 × 2.1 mm panel-mount barrel socket | 1 | [Amazon example](https://www.amazon.com/dp/B083W2YGXF) | Confirm polarity, current rating, and fit. |
| 2.5 mm mono panel-mount jack | 3 | [ACE4Parts](https://ace4parts.com/collections/2-5mm-connector/products/mono-2-conductor-2-5mm-snap-in-type) | For the three ThermoWorks probe connections; confirm mechanical fit and tip/sleeve contacts. |
| Right-angle 3.5 mm stereo pigtail | Optional | [Adafruit](https://www.adafruit.com/product/1700) or [Amazon example](https://www.amazon.com/dp/B0GR94SSRJ) | Listed as a wiring accessory only; it is **not** a direct mate for the probes' 2.5 mm jacks. Check the intended use before ordering. |

The DipTrace layout also contains a common-cathode RGB LED, three 100 kΩ 0805 resistors for the probe dividers, one 470 Ω 0805 LED resistor (R4), headers, and JST-style sensor/power connectors. Select exact resistor, LED, connector, and header part numbers after validating the circuit and footprints.

## Before fabricating the PCB

1. The layout feeds the Makerfabs ADC module from **5 V** and runs SDA/SCL directly to the Pi's **3.3 V GPIO**. Check the module schematic or measure its I²C idle voltage. If the module pulls I²C up to 5 V, revise the board to power it safely from 3.3 V with compatible sensor signals, or add proper bidirectional level shifting. An ADS1115 board from another supplier may also have a different footprint.
2. The revised DipTrace file specifies **R4 = 470 Ω, 0805** in the RGB LED's common-cathode leg, shared by all three colors. A shared resistor makes current and color balance vary as more channels light. For the next board revision, put **one resistor in series with each of the red, green, and blue anodes**, and connect the common cathode directly to ground. The owner's OWOFYDR chart lists red forward voltage of 2.0–2.2 V and green/blue of 3.0–3.2 V **at 20 mA**. With the Pi's 3.3 V GPIO, 330 Ω for red and about 150 Ω for each green/blue channel are cautious *test starting points*, not verified production values. Green and blue have little voltage headroom at 3.3 V and may be dim or inconsistent. Measure actual current and brightness with the purchased LED and keep each GPIO within its current limit; for reliably brighter green/blue use an appropriate driver and supply rather than applying 5 V to Pi GPIO.
3. Confirm the Pi power input path, connector polarity, regulator/rail voltage, and grounding on the actual board. Verify every sensor's output is within the ADC's powered input range.
4. The software's thermistor and pellet conversions reflect the original installation. Verify measured temperatures against a trusted thermometer and calibrate the hopper after assembly.

See [installation and wiring](../docs/INSTALL.md) for the software configuration. ThermoWorks describes its probes for its own instruments; using them with this custom monitor depends on the project's divider and calibration, not manufacturer support.
