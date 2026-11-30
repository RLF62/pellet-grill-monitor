# Optional PCB-mounted ADS1115 design

This is a wiring and component plan for a **future PCB revision assembled with a bare ADS1115**. It does not describe the existing OSH Park board or the Makerfabs module footprint in `pellet-grill-monitor(3).dipxml`. Do not order the current shared PCB expecting these parts to fit. The future schematic, footprint, sensor ranges, and assembled board still need electrical review and testing.

The current monitor has **one ADS1115 at I²C address 0x49**. It reads three temperature probe dividers on AIN0–AIN2 and the analog Sharp pellet distance sensor on AIN3. The pellet sensor itself has no I²C address. The installer already configures `dtoverlay=ads1115,addr=0x49`, so make 0x49 the assembled default. The historical reason for choosing 0x49 is not documented.

## ADC and Pi wiring

Use Texas Instruments **ADS1115IDGST**, the 10-pin VSSOP (DGS) package, with its *DGS-specific* land pattern and pin-1 mark. ADS1113 is a two-input device and cannot replace this four-channel ADS1115. The SOT and X2QFN versions need different footprints.

| ADS1115 pin | Signal | Future PCB connection |
| --- | --- | --- |
| 1 | ADDR | Center of address selection: to 3.3 V for **0x49** or ground for 0x48; never both or floating |
| 2 | ALERT/RDY | No connection; optional unpopulated test pad |
| 3 | GND | Pi ground and analog ground return |
| 4 | AIN0 | Grill air-probe divider signal |
| 5 | AIN1 | Food probe 1 divider signal |
| 6 | AIN2 | Food probe 2 divider signal |
| 7 | AIN3 | Pellet sensor analog output, after the input divider below |
| 8 | VDD | Pi **3.3 V**, bypassed to pin 3 |
| 9 | SDA | Pi physical pin 3 / GPIO2 / SDA1 |
| 10 | SCL | Pi physical pin 5 / GPIO3 / SCL1 |

The Pi's I²C bus already has pull-ups to 3.3 V. Do not add 5 V pull-ups or run a 5 V ADC module's unknown I²C pull-ups straight into the Pi. The bare ADS1115 uses 3.3 V here so it shares the Pi's logic voltage.

## Address selection for PCB assembly

Fit two alternative 0 Ω resistor footprints, both joining at U1 pin 1 (ADDR):

| Position | Other pad | Assembly state |
| --- | --- | --- |
| R_ADDR49 | 3.3 V | **Fit 0 Ω by default: address 0x49** |
| R_ADDR48 | Ground | Do not fit; fit instead of R_ADDR49 only for a deliberate 0x48 build |

Silkscreen both positions `49` and `48`. Never fit both, as that shorts 3.3 V to ground. A three-pad solder jumper with the center at ADDR is a hand-assembly alternative. Keep the installer at 0x49 for the default build; changing the hardware to 0x48 also requires changing the device-tree overlay and rebooting.

## Sensors and analog supply

| Function | Future PCB connection |
| --- | --- |
| Three probe dividers | Preserve one **100 kΩ** resistor from 3.3 V to each probe signal and connect the other side of each probe to ground; signals go to AIN0, AIN1, and AIN2 respectively. Verify the actual probe resistance, tip/sleeve wiring, and temperature conversion with measured values. |
| Pellet distance sensor | Supply the Sharp GP2Y0A21YK0F with **5 V** and common ground. Its analog output goes through R_PEL_TOP **10 kΩ** to AIN3; R_PEL_BOTTOM **10 kΩ** connects AIN3 to ground. This nominally halves the voltage so a 5 V sensor output cannot overdrive a 3.3 V-powered ADC. |
| ADC bypass | C_ADC **0.1 µF** ceramic between U1 VDD and GND, placed close to the pins. |
| Sensor supply bypass | C_PEL **10 µF**, rated at least 10 V, from 5 V to ground near the pellet sensor connector; verify the sensor's cable and supply behavior. |

All inputs must remain within the powered ADC's GND-to-VDD range. Check power sequencing and real sensor voltages before attaching the Pi. The divider is a proposed protection/level plan for the future board, not a change to the existing board.

## New parts for the assembled-chip option

| Qty | Component | Specification / note |
| ---: | --- | --- |
| 1 | U1 | ADS1115IDGST, TI, VSSOP-10 (DGS) |
| 1 | C_ADC | 0.1 µF ceramic, 10 V or higher, close to U1 |
| 1 | R_ADDR49 | 0 Ω jumper resistor; populate by default |
| 1 optional | R_ADDR48 | 0 Ω alternate jumper resistor; **do not populate with R_ADDR49** |
| 3 | R_PROBE0–2 | 100 kΩ, 1%, for the existing probe divider topology |
| 2 | R_PEL_TOP and R_PEL_BOTTOM | 10 kΩ, 1%, pellet output divider |
| 1 | C_PEL | 10 µF, 10 V or higher, near pellet sensor connector |

The Pi, probe connectors, Sharp sensor, LED and its individual resistors, power connector, and mechanical parts remain in the [main parts list](PARTS.md).

## Software and first-build checks

The existing [collector](../collector.py) expects AIN0 = grill, AIN1 = probe 1, AIN2 = probe 2, and AIN3 = pellet. It reads raw ADC counts, and its thermistor conversion is tuned to the original installation. Running the ADS1115 at 3.3 V and halving the pellet output **changes the raw counts**. Before treating a new PCB as a drop-in replacement, measure actual probe and pellet voltages and raw counts, review the ADC gain and temperature conversion, compare each probe with a trusted thermometer, and recalibrate the pellet Empty and Full values in Settings. The existing saved pellet calibration must not be reused blindly.

The currently shared PCB still uses a 5 V Makerfabs ADC-module connection. Its 5 V/I²C compatibility warning in [ASSEMBLY.md](ASSEMBLY.md) remains applicable to **that** prototype.
