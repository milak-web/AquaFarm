# Changelog

## 1.0.0
Initial static dashboard, shared intelligence engine, IndexedDB state, offline cache, editable zones, controls, scenarios, reports and comparison tests.

## 1.1.0
Replaced overview and farm pages with an orbitable 3D ecosystem, locally bundled Three.js, interactive ESP32 hardware scene, animated connections and scene-based controls.

## 1.2.0
Preserve the WebGL renderer across simulation ticks to remove recreation flashes. Smooth camera orbit, zoom and preset transitions; add panning and five fixed viewpoints. Add 2D root-zone cutaway, live probe readings, irrigation pulse and wetting/drying animation. Cache static shadows and stop 3D drawing while in soil view. Limit manual water delivery to target soil storage.

## 1.3.0
Added Arabic/English switching with locally saved preference, RTL layouts, translated 3D labels, component explanations, soil scene, management pages, accessibility labels and alerts. Language changes preserve canvas, camera and form values.

## Deployment preparation
Added static packaging and GitHub Pages branch publishing. An inactive Actions workflow example is included for optional future use.

Added live website and source repository links at the top of About AquaFarm, with Arabic labels.

## 1.4.0
Replaced simplified 3D electronics with a movable Wokwi Elements circuit workspace, pin-attached signal/power wires, component removal/restoration, local layout persistence, zoom/fit/focus and state-linked sensor knobs/OLED/indicator. Added illustrative ECHO divider and LED resistor. Rebuilt mobile navigation as a drawer and collapsible scene sheets; added phone scene selector, touch zoom, and reduced mobile rendering cost. Expanded Arabic translations.

## 1.4.1
Replaced the soil wetness ellipse with clipped, smoothly blended earth-color shading under the ground. Dry cracks fade as moisture rises; added a dry/moist/wet legend. Moisture controls keep inspector readings synchronized while focused.

## 1.4.2
Added versioned asset URLs throughout the module graph to bypass older browser HTTP caches. Service worker removes obsolete AquaFarm caches, preserves stored farm data, and supports offline navigation with query URLs. Added update notices, visible build identifier, and a direct soil-scene link.
