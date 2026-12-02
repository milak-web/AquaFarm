# AquaFarm

[Open AquaFarm](https://milak-web.github.io/AquaFarm/) · [Source repository](https://github.com/milak-web/AquaFarm)
Every Drop Matters. Every Crop Counts.

Static browser-only university prototype. No backend, API key, CDN, build step, or hosted database. JavaScript modules share a deterministic intelligence engine. IndexedDB stores the farm; a service worker caches assets after the first visit.

## Start / stop / test
From this folder, run `python -m http.server 8080 --bind 127.0.0.1`, then open http://127.0.0.1:8080. Stop with Ctrl+C. Run automated tests with `npm test` (Node 18+). Do not open index.html directly: modules and IndexedDB require an HTTP origin.

## GitHub Pages
GitHub Pages publishes directly from **main / (root)**. `.nojekyll` makes the project a plain static site. Push changes to `main` and GitHub rebuilds the website automatically. There is no backend, external database or runtime installation.

To reconfigure hosting: Settings → Pages → Deploy from a branch → main → / (root). The optional workflow example in `docs/github-actions-pages.yml.example` is inactive; enabling it would require workflow permission and switching the Pages source to GitHub Actions.

`npm run build` prepares a separate static artifact in `dist/` if needed for another host. The committed site works directly from the repository root.

## Demonstration
Advance an hour or run accelerated time (one simulated hour per second). Lower tank volume in Settings to trigger conservation. Lower crop moisture in Crop Intelligence to change priority. Emergency stop blocks water use. Refill restores supply; clear stop explicitly after an emergency stop. Scenarios run on copies. Analytics compares two policies from identical conditions. Export history or download a JSON backup. Backup restoration is not implemented.

## Limits
This version is a functional static prototype, not completion of every original specification. Live ESP32/Wokwi/MQTT, firmware artifacts, calibrated agronomy, sensor telemetry, schedule editor, forecast accuracy scoring, and backup import are not implemented. No physical or production safety certification. Local data is per browser/origin and can be cleared by browser settings. Use JSON exports for retention.

See docs/architecture.md and PROJECT_STATUS.md.

## Immersive experience
The opening screen is an interactive 3D farm. Drag to orbit, scroll to zoom, click objects to inspect. Inside the controller opens the ESP32 and connected sensor view. All Three.js runtime assets and its MIT license are bundled under vendor/; npm install is unnecessary for deployment. Requires a browser with WebGL support.

## Camera and underground scene
Camera places focus the reservoir, crop rows, pipes/pump, controller or whole farm. Drag to orbit; Shift+drag or right-drag to pan; scroll or +/- to zoom; reset restores overview. Beneath the soil opens a 2D cutaway; choose a crop and run time. Irrigate this zone applies one virtual hour of safety-limited manual watering, then returns to the previous mode. Emergency stop blocks that action. All sensor values remain simulated.

Run immersive regression with `python tests/immersive_check.py` (Playwright and Chromium required), alongside `npm test`.

## Languages
Use the العربية / English button to switch languages. Arabic mirrors interface panels to right-to-left and translates scene labels, component descriptions, controls, forms and reports. The preference is stored locally. Switching does not reload the 3D scene or change crop configuration. Technical device identifiers remain unchanged. Editable crop names and growth-stage inputs retain their stored values.

## Circuit workspace and phone layout
Inside the controller now uses the official MIT-licensed Wokwi Elements drawings (version 0.48.3), bundled locally under vendor/. Drag component headers to reposition parts; wires stay attached to named pins. Remove a part with × and restore it from Components. Fit circuit shows the whole circuit; Focus part enlarges the selected part. Scroll or pinch to zoom, and drag empty space to pan. Layout changes are stored separately in localStorage and do not remove farm zones. The three potentiometers represent soil sensors; their knobs update simulated soil moisture. The OLED and indicator show the same local farm state.

These are authentic Wokwi component visuals, not the Wokwi ESP32 execution engine. There is no firmware emulation or analog electrical simulation. The diagram is illustrative: real installations need a validated power supply, sensor calibration, pull-ups, appropriate motor drivers and electrical protection. The LED is a pump-command indicator, not a motor driver. HC-SR04 ECHO is illustrated with a voltage divider.

On phones, Menu opens a drawer and the scene selector changes views. Details, Controls and Views open bottom sheets; Hide panels clears them so you can see the scene. Two fingers zoom the farm or circuit. Mobile uses a reduced graphics pixel ratio; circuit and soil modes suspend 3D rendering.

Run the responsive/circuit checks with `python -X utf8 tests/mobile_circuit_check.py`. These tests use emulated touch viewports, not a physical handset.

Wokwi Elements source and license: https://github.com/wokwi/wokwi-elements .

## Browser updates
For a release, update version labels and run `node scripts/stamp-release.mjs 1.4.2` with the new version before committing. The script versions every local module import and top-level stylesheet/script URL and regenerates the offline manifest. New service workers clear old asset caches without deleting IndexedDB or preferences. Existing loaded tabs keep their running code until reloaded. A notice offers reload when a later worker activates. `?scene=soil` opens the underground scene directly.
