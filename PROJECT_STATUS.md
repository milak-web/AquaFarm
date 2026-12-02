# Project status

Static edition implemented. All ten views have browser implementations. No external backend required. Automated engine and browser checks are being recorded in docs/testing.md. Original hardware milestones are deferred; live integration is unexecuted. Forecasts use baseline environmental adjustment rather than historical moving averages. Theme preference is session-only. Virtual refills are explicit user actions. Minimum switching intervals and sensor-specific timeout models remain unimplemented.

Immersive revision: 3D farm and controller scenes implemented and visually inspected. Orbit, zoom, device selection and accelerated simulation available. Hardware wiring is illustrative, not electrically validated.

1.2: Stable scene updates replace per-tick remounts. Soil scene and camera places implemented. Irrigation pulse executes the actual water-balance engine with safety checks. Soil depth, wetting shape, evaporation and ADC wiring are explanatory illustrations rather than physical sensor/fluid models.

1.3: Arabic language support implemented with RTL, scene labels and component explanations. English/Arabic switching persists per browser origin; no external translation service or network fonts required. User-entered profile values and export schemas are retained.

GitHub release preparation: account access verified, repository name AquaFarm available. Static packaging and optional workflow example added. Repository created at https://github.com/milak-web/AquaFarm. GitHub Pages enabled from main / (root) at https://milak-web.github.io/AquaFarm/. Publishing checks are recorded in docs/testing.md. No credentials are stored in source.

About section now includes direct links to the live site and GitHub repository.

1.4: Official Wokwi Elements component drawings are integrated locally. This is a circuit visualization/editor connected to the software farm model, not actual ESP32 firmware execution. All displayed wires are illustrative; no claim of electrical or Wokwi firmware verification. Phone layouts have a collapsible drawer and details/control/view sheets. Circuit component layout is stored separately from farm data.

Soil cutaway now represents moisture through ground shading, with no floating ellipse. Shading is an illustrative rendering of the shared zone moisture; spatial detail is not a depth-based hydrology model.

Release 1.4.2 addresses stale loaded assets. Fresh public-render check of the prior soil fix found zero bubble ellipses; users with older open tabs need a new navigation. Versioned URLs and a cache-bypassing release link now make the active build identifiable.
