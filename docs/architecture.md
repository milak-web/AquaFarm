# Architecture and academic defense
Virtual state → engine.js → simulation step → IndexedDB → app.js views.

The UI never needs a backend. storage.js is the persistence boundary; engine.js has pure forecast and comparison functions. A future adapter can translate device telemetry into the same state, but browser MQTT needs a broker supporting WebSockets and is outside this release.

## Formulas
Usable liters = max(0, volume − reserve). Daily demand is baseline demand multiplied by clamp(1 + (temperature −25) ×0.025 + (50−humidity) ×0.004, 0.5, 2). Remaining days = usable / demand; zero demand returns unknown/infinite display. Budget = min(demand, usable / refill days). Unknown refill does not invent a date. Shortage = max(0, demand × days − usable).

Priority normalizes moisture deficit, crop vulnerability, growth sensitivity, delay and environmental heat; configured weights are normalized by their total. Allocation first distributes minimums ordered by relative irrigation delay, then distributes weighted extras. This reduces starvation but cannot guarantee survival. The soil bucket assumes 2 liters per square meter per percentage point; efficiency governs soil gain, while tank depletion uses gross irrigation liters. Weather stays fixed. These are illustrative coefficients, not field recommendations.

## Scientific comparison
Both policies receive independent copies of the same initial state, weather, reserve and duration. Traditional irrigation applies baseline daily demand every 24 elapsed hours; AquaFarm applies budgeted hourly amounts. Both retain reserve protection. Report consumption with critical crop hours and unmet demand; lower consumption alone is not success. Results are model-dependent and not research evidence about real farms.

## References
FAO 56, Crop evapotranspiration (Allen et al., 1998): https://www.fao.org/4/x0490e/x0490e00.htm . Context for crop/soil/climate dependence; this application does not implement its full equations.
Wokwi official agent documentation: https://docs.wokwi.com/wokwi-ci/agent-skills . Official CLI skills require a token. No Wokwi run was performed. The user's static-only requirement supersedes the original Python/MQTT architecture.

## Privacy and reliability
No telemetry leaves the browser. Crop labels are HTML escaped. Settings validate bounds and reserve/capacity consistency. Commands are local simulation only. Do not expose this prototype as a controller for physical pumps. Service-worker updates may require closing old tabs; clear site data to reset a broken cache.

## Scene lifecycle
world.js owns one renderer per mounted immersive view; updateWorld replaces only its state reference, labels and readouts. Simulation ticks preserve the canvas and camera. disposeWorld stops animation and releases GPU resources when leaving the view. Orbit/zoom/target transitions use time-based exponential damping. Shadows are cached between scene changes; soil view suspends WebGL draws. The SVG cutaway reads the same zone state as the 3D scene; animated droplets and wetting depth are illustrative, not independent telemetry.

## Localization
i18n.js holds the Arabic dictionary and language preference. A scoped MutationObserver translates text and accessibility attributes after UI updates, retaining original source text in WeakMaps for English restoration. It disconnects during translation to avoid mutation loops. Form values, IDs and event bindings are untouched. Canvas labels explicitly call t(); a language event redraws textures without remounting WebGL. CSS mirrors interface panels; the farm geometry and wiring are not mirrored.

## Circuit presentation and responsive shell
circuit.js mounts official @wokwi/elements 0.48.3 custom elements from a locally vendored bundle. Component pinInfo provides wire anchor positions. Pointer gestures move component headers or pan/zoom the workspace; layout data is clamped and saved in a separate localStorage key. Potentiometers update the shared zone state through a callback; they do not execute ESP32 code. Removing a visual part does not disconnect software telemetry or change engine safety rules. This separation is explicit in the UI and README.
mobile.js controls the navigation drawer and keyboard focus. mobile.css defines a phone scene selector and mutually exclusive bottom sheets. Desktop component descriptions remain available; mobile descriptions are initially collapsed. The 3D loop pauses in controller/soil scenes, and the scene canvas is preserved across state ticks. Font and layout localization reuse i18n.js.

Wokwi Elements primary source: https://github.com/wokwi/wokwi-elements (MIT; visuals only, no functional simulator). Circuit editor behavior reference: https://docs.wokwi.com/guides/diagram-editor . Runtime and license are vendored so no CDN is needed.
