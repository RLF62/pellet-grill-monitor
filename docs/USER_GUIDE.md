# User guide

[README](../README.md) · [Install and hardware](INSTALL.md)

## Your first cook

1. Open the monitor address printed during installation on a phone or computer connected to the same trusted LAN. Check that **Last sample** advances and that the grill and connected probe temperatures look reasonable. If a reading is missing, use [When readings stop](#when-readings-stop).
2. In **Settings**, select °F or °C, then calibrate the hopper with stable **Empty** and **Full** readings. Compare temperatures with a trusted thermometer before relying on alerts.
3. If using Pushover, open **Notifications**, save the application token and user key, enable the alerts you want, and send a test. Leave them off if you do not want messages.
4. Open **Cook Presets**, save a cook name and targets, then activate it. This starts a fresh chart session and may send a cook-start alert if enabled. Set the actual grill temperature on the grill itself.
5. Watch the gauges and pellet level during the cook. Estimates can move as new readings arrive. Stop the cook in **Cook Presets** when finished; the session remains in **View saved cook history**.
6. Before changing SD cards or reinstalling, use **Settings → Download your grill data**. For normal power-off, use **Shut down Pi…** and wait for activity to stop before unplugging it.

## Dashboard

![Dashboard with live gauges, target marks and chart](images/dashboard.png)

The dashboard shows the grill, two probes, pellet hopper, Pi temperature and Wi-Fi signal with its network name. Beside **Last sample**, a bar shrinks from right to left as it counts down to the next expected sensor reading. It shows “Waiting for next reading” if the collector is late; the countdown restarts when a new reading arrives. The dashboard refresh interval controls how quickly it can notice that reading. A missing probe is shown as unavailable. Target marks on gauge rings show where saved temperature goals fall on the scale; they do not set the grill thermostat.

- Click a gauge ring to change its color and the matching chart trace. Click the colored line in the pellet hopper box to change its trace color.
- Hover a chart line, or tap near it, for the time, sensor name and value. Click a legend item to hide or show that trace. Pellet level has its own percentage scale.
- The active cook appears on the front page. Activating a preset starts a fresh chart session; older readings remain stored.
- The pellet box warns when the raw sensor signal falls outside its calibrated range. A steady downward trend can show an approximate number of hours of pellets remaining; a changing or short trend shows no estimate.
- Estimated time to target appears below each gauge when the current cook has a target and recent readings show a rising trend. The estimate recalculates with every new sensor sample and may change substantially during warmup. A moved probe begins a new trend; cooling or steady readings show “calculating” until there is a useful rise. A missing probe shows no estimate.

## Calibrate temperature probes

In **Settings → Calibrate each temperature input**, compare the grill air probe or a food probe with a trusted thermometer at a stable temperature near your usual cooking range. Select **Start calibration** beside the input you are checking. Only that input updates from the ADC every second. Once the reading stabilizes, select **Stop calibration** to hold it, enter the trusted reference temperature, then save. Starting another input switches the live reading to that input. A disconnected or unavailable probe leaves its monitor field blank. A separate correction is kept for Grill air (A0), Food probe 1 (A1), and Food probe 2 (A2). Repeat for the other connected probes. A correction affects future samples, chart points, estimates, and alerts; existing cook history is left intact. Use **Clear correction** for a replacement probe or to return an input to its uncorrected reading.

The grill air probe TX-1003X-AP must not be immersed in water. You can check the food probes in a crushed-ice bath at 32°F (0°C), but a comparison closer to cooking temperature is more useful for cooking. If the difference is large or changes with temperature, inspect the sensor and conversion formula rather than forcing a one-point correction.

## Cook Presets

![Saved cook targets](images/cooks.png)

Open **Cook Presets** to save grill, Probe 1 and Probe 2 targets and a descriptive name. Leave a probe blank when unused. Edit or delete presets as recipes change. Activate one for the current cook; only one is active at a time. Stop the cook or activate another to end its current chart session. Verify safe food temperatures independently.

Select **View saved cook history** to reopen a session chart or download its complete CSV. The chart uses the selected °F or °C display preference. The CSV retains the original Fahrenheit sensor values and raw pellet counts. Sessions are saved when you start a preset and closed when you end or restart it; older samples remain in the same data file.

## Settings

![General Settings with page name, update intervals, gauges, and RGB LED brightness](images/settings-general.png)

![Pellet sensor calibration with live readings and empty/full capture](images/settings-pellet-calibration.png)

![Software update controls](images/settings-software-updates.png)

Set **Page name** to the label you want in the page header and browser tab (up to 60 characters). Choose **Fahrenheit** or **Celsius** for the dashboard, chart axis and hover readings, cook preset targets, and alert temperatures. Existing saved readings and targets are converted for display; selecting a unit does not rewrite them. Set the **sensor sample interval** to 10–300 seconds (default 60) and **dashboard refresh** to 2–60 seconds (default 15). A faster refresh does not create more sensor samples; the collector applies a changed interval after its current sleep. Toggle 10°F gauge tick marks (longer every 50°F) without hiding target marks. Uncheck **Show estimated time to target** to hide predictions.

For **Pellet sensor calibration**, press **Start live readings** to update the raw sensor value and level each second. Empty the hopper, wait for a stable reading, choose **Use current reading for Empty**, and save. Fill the hopper, choose **Use current reading for Full**, and save. Press **Stop live readings** when finished; normal collector sampling continues at its configured interval. You may also type the raw counts. The two readings must differ by at least 500 counts; their order can be reversed for sensors whose signal decreases as the hopper fills. The defaults are 5000 empty and 24600 full. **Restore defaults** discards your calibration. A near-ground disconnected signal is shown as **Sensor unavailable** instead of an empty hopper when the sensor uses a rising signal. Check the physical pellet level independently until you have verified both endpoints.

On installations with the optional RGB status LED, the brightness slider controls all three colors. The LED starts early in the OS boot: blue flashes while Wi-Fi connects, red flashes if still disconnected after 30 seconds, and green stays steady once connected. It cannot light during the Pi's firmware boot before Linux starts the GPIO service. Set brightness to 0% to turn it off.

In **Update from GitHub**, select **Check for updates** to compare installed and available versions. If a newer release appears, select **Install update** and refresh this page after the services restart. Saved settings, readings, and cook presets remain in place.

In **Download your grill data**, save a backup ZIP before changing SD cards or reinstalling. It contains readings, cook presets and history, calibration, update preferences, and alert settings. Pushover keys and session secrets are excluded, so configure Pushover separately on a replacement card.

At the bottom of **Settings**, choose **Shut down Pi…**, review the confirmation, then choose **Yes, shut down safely**. The screen displays shutdown in progress while the Pi stops its services and writes data to the SD card. Wait at least 30 seconds and for the Pi activity to stop before removing power. The button does not control the grill. Power the Pi back on to resume readings and alerts. The shutdown service is limited to this one action and is installed by the fresh installer or web updater.

## Notifications

Open **Notifications** to save a Pushover application token and user key, select individual alerts, and send a test message. When **Notify when a new cook starts** and the main alert switch are enabled, activating a preset sends its name and the latest grill temperature, pellet level, and Wi-Fi signal. Readings older than three minutes are shown as unavailable. A routine snooze also pauses cook start messages. The worker continues when the browser is closed. Credentials stay in the Pi's Git-ignored `private/` directory. Check alert thresholds and test delivery before relying on them.

You can snooze routine alerts for 30 minutes, 1 hour, or 4 hours and resume them early. Low pellets alert on the first valid sample at or below the selected threshold, even when an unavailable sensor sample came before it. The alert sends once and rearms after the level rises more than five percentage points above the threshold. **Check pellet sensor** alerts when a sample is missing or outside the calibrated range, once until two valid samples arrive. Optional repeating alerts for grill deviation or low pellets use Pushover emergency priority and repeat every minute for up to 30 minutes until acknowledged. These urgent alerts still send during a routine snooze. **Delivery status** shows the last send attempt and whether Pushover accepted it. Alerts are disabled until you turn them on.

### Traeger notification icon

![Traeger Pushover icon](../static/pushover-icon.png)

Download [the 72 × 72 PNG](../static/pushover-icon.png). On the Pushover website, open the application whose API token is entered in **Notifications**, choose **Edit**, and upload this image as its application icon. Send a test notification afterward. The app icon is managed by Pushover for that token; no icon setting is needed in the Pi's message sender.

## When readings stop

Check the last sample timestamp, then on the Pi run `sudo systemctl status traeger-collector traeger-monitor traeger-notifications` and `sudo journalctl -u traeger-collector -n 50 --no-pager`. Verify ADC channels and wiring with the [hardware guide](INSTALL.md). Reload the page if the browser itself is stale.

