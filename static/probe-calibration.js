"use strict";
(() => {
  const section = document.getElementById("probe-calibration");
  if (!section) return;
  const fields = [...section.querySelectorAll("[data-probe-channel]")];
  const buttons = [...section.querySelectorAll("[data-probe-start]")];
  const status = document.getElementById("probe-live-status");
  let active = null;
  let busy = false;
  function buttonsState() {
    for (const button of buttons) {
      const selected = active === button.dataset.probeStart;
      button.textContent = selected ? "Stop calibration" : "Start calibration";
      button.setAttribute("aria-pressed", String(selected));
    }
  }
  async function refresh() {
    if (!active || busy || document.hidden) return;
    const channel = active;
    busy = true;
    try {
      const url = new URL(section.dataset.url, location.href);
      url.searchParams.set("channel", channel);
      const response = await fetch(url, {cache: "no-store"});
      if (!response.ok) throw new Error("ADC unavailable");
      const data = await response.json();
      if (active !== channel) return;
      const field = fields.find(input => input.dataset.probeChannel === channel);
      const valid = typeof data.reading === "number" && Number.isFinite(data.reading);
      field.value = valid ? data.reading.toFixed(1) : "";
      status.textContent = valid
        ? `Reading ${channel} every second. Select Stop when it stabilizes.`
        : "That temperature input is not reporting a valid reading.";
    } catch (_) {
      if (active === channel) {
        fields.find(input => input.dataset.probeChannel === channel).value = "";
        status.textContent = "Temperature input unavailable. Check the probe and ADC.";
      }
    } finally {
      busy = false;
    }
  }
  for (const button of buttons) {
    button.addEventListener("click", () => {
      const channel = button.dataset.probeStart;
      if (active === channel) {
        active = null;
        status.textContent = "Reading held. Enter the trusted reference and save, or start again.";
      } else {
        active = channel;
        fields.find(input => input.dataset.probeChannel === channel).value = "";
        status.textContent = "Starting live reading…";
        refresh();
      }
      buttonsState();
    });
  }
  setInterval(refresh, 1000);
  document.addEventListener("visibilitychange", () => { if (!document.hidden) refresh(); });
})();
