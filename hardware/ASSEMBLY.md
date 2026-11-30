# Assemble and check the pellet grill monitor board

[Start here](../README.md) · [Parts and suppliers](PARTS.md) · [Pi installation](../docs/INSTALL.md)

This guide describes the owner-supplied `pellet-grill-monitor(3).dipxml` layout. A [separate future-board plan](ADS1115_ONBOARD.md) describes a directly mounted ADS1115 with a selectable 0x49/0x48 address; it is **not** represented by this prototype or its OSH Park link. The owner also supplied a file named `GRILL_MAKER_RASPi.v12_gerber.zip`, but the Gerbers and the [shared OSH Park project](https://oshpark.com/shared_projects/Cw0KDfW4) have **not** been independently compared with that DipTrace revision. Check the fabrication preview against the layout before ordering. The board has not been validated as an assembled build.

## 1. Gather the parts

Use the [bill of materials and supplier links](PARTS.md). The DipTrace component **Value** field identifies the Makerfabs MSO1115AD ADC module, SC0721 Pi Zero 2 W, ThermoWorks TX-1003X-AP and TX-1004X-SP probes, and Olimex SNS-GP2Y0A21YK0F pellet sensor. The RGB LED footprint is generic; SparkFun COM-00105 is a documented common-cathode candidate, subject to mechanical fit and lead verification. The three 100 kΩ and three LED resistors are 0805 SMD parts. JST PH PCB headers need separate matching housings, contacts, and wired leads.

Do not substitute a common-anode RGB LED. The monitor drives the color GPIO outputs high to light a common-cathode LED.

## 2. Identify the LED pads before soldering

On the **component/top side**, with the footprint's flat edge on the left, its four holes are, left to right:

| Physical position | Color or connection | DipTrace pad label | Pi connection |
| --- | --- | --- | --- |
| Leftmost | Red | 4 Red | GPIO17, physical pin 11, through R5 330 Ω |
| Second | Common cathode | 3 Common Cathode | Board ground; no series resistor |
| Third | Green | 2 Green | GPIO27, physical pin 13, through R6 150 Ω |
| Rightmost | Blue | 1 Blue | GPIO22, physical pin 15, through R7 150 Ω |

SparkFun's [COM-00105 page](https://www.sparkfun.com/led-rgb-clear-common-cathode.html) identifies the longest lead as the common cathode and lists red, green, and blue forward voltages of about 2.0, 3.2, and 3.2 V. Its [common-cathode wiring example](https://learn.sparkfun.com/tutorials/sik-experiment-guide-for-arduino---v33/experiment-3-driving-an-rgb-led) shows the physical **Red – Common – Green – Blue** sequence. DipTrace labels the same footprint positions in reverse numerical order; look at the flat edge and actual pads, not just the numbers. Confirm the purchased LED with a current-limited test before insertion. SparkFun's wiring example uses different resistor values and a different controller; use the PCB values listed here for the initial Pi test.

## 3. Assemble without the Pi connected

1. Inspect the bare board for shorts, missing holes and a matching footprint for the **actual** ADC module and LED. Verify the 2.0 mm JST PH header footprints and cable exits.
2. Place R1–R3 at 100 kΩ, R5 at 330 Ω, and R6–R7 at 150 Ω. The old shared resistor R4 is absent in this revision.
3. Fit the chosen connectors and LED in the verified orientation. Check the barrel connector's center-positive polarity and every mating cable's pin order.
4. Use continuity mode to check for shorts between 5 V and ground and between 3.3 V and ground. Verify each LED color GPIO passes through its own resistor and the common cathode reaches ground. Physical Pi pin 9 is unused in the DipTrace file; other header ground pins connect to the board's ground net.

## 4. Verify power and signals before mating the Pi

The DipTrace layout identifies the ADC as a ten-pin header for the Makerfabs MSO1115AD and uses 5 V on the module supply. **Do not assume its SDA/SCL lines are 3.3 V safe** from the ADC chip's name alone. Check the exact module schematic or measure the idle SDA/SCL voltage while the board is powered without the Pi attached. The Pi's GPIO is 3.3 V only. If the module pulls I²C to 5 V, revise the power/level-shifting arrangement before connecting it. Check the 5 V rail at the Pi power pins under load, sensor output voltages against the ADC supply, and common ground. Resolve any uncertain connection before powering the Pi through this board.

## 5. Install and check readings

Follow the [fresh Pi installation](../docs/INSTALL.md), including the ADS1115 overlay at `0x49`. After the requested reboot, check that the dashboard's **Last sample** advances. Compare grill and probe temperatures against a trusted thermometer. In Settings, capture stable empty and full pellet-sensor readings; do not treat the default calibration as correct for another hopper. Enable the RGB service only after the LED and resistors are checked. Test red, blue and green states and adjust brightness in Settings. A green or blue LED may be dim on 3.3 V because it has little voltage headroom.

If readings or alerts fail, see [When readings stop](../docs/USER_GUIDE.md#when-readings-stop). The monitor does not control the grill; verify the grill and food temperatures independently.
