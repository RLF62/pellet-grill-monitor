"use strict";
(() => {
  const section = document.getElementById("probe-calibration");
  if (!section) return;
  const fields = [...section.querySelectorAll("[data-probe-channel]")];
  const status = document.getElementById("probe-live-status");
  let busy = false;
  async function refresh() {
    if (busy || document.hidden) return;
    busy = true;
    try {
      const response = await fetch(section.dataset.url, {cache: "no-store"});
      if (!response.ok) throw new Error("ADC unavailable");
      const data = await response.json();
      let available = 0;
      for (const field of fields) {
        const reading = data.readings[field.dataset.probeChannel];
        const valid = typeof reading === "number" && Number.isFinite(reading);
        field.value = valid ? reading.toFixed(1) : "";
        if (valid) available++;
      }
      status.textContent = available
        ? `Live readings updating every second · ${available} of 3 temperature inputs available.`
        : "No temperature probes are reporting a valid reading yet.";
    } catch (_) {
      for (const field of fields) field.value = "";
      status.textContent = "Temperature sensors unavailable. Check the ADC and refresh this page.";
    } finally {
      busy = false;
    }
  }
  refresh();
  setInterval(refresh, 1000);
  document.addEventListener("visibilitychange", () => { if (!document.hidden) refresh(); });
})();
