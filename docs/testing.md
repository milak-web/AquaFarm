# Execution report

Passed: 10 Node engine tests; all ten routes render in Chromium; isolated scenario; comparison; IndexedDB persistence after reload; 390px mobile no horizontal overflow; no browser page errors. Screenshots captured.

Unexecuted: Wokwi/MQTT, physical safety, cross-browser checks, original 30-case matrix, offline network-disconnection test.

Immersive checks: Chromium rendered farm and controller; board navigation and simulation worked without page errors. Ten engine regressions passed. Screenshots ecosystem.png and controller.png inspected. Earlier browser_check.py targets legacy overview markup and needs updating before reuse.

## 1.2 execution verification
Passed `npm test`: 11 tests including target-moisture delivery cap.
Passed `python tests/immersive_check.py`: canvas identity preserved across four running ticks; no WebGL context loss; five camera presets; orbit and wheel zoom; scene switching; probe moisture updates; actual manual watering increases moisture; emergency stop disables watering and shows drying; crop selector; 390px viewport without horizontal overflow; no browser page errors. Desktop and mobile soil screenshots captured and visually inspected. This establishes functional regression, not a benchmark across all GPUs or devices. Hardware sensors remain simulated.

## 1.3 Arabic localization verification
Passed `python -X utf8 tests/arabic_check.py`: Arabic scene headings and controller descriptions, underground scene, translated management routes, RTL, persisted preference after reload, English restoration, unchanged form inputs, same canvas across language switch, running/pausing simulated time in Arabic, moisture updates, mobile no horizontal overflow, no browser page errors. Arabic farm/controller/soil/mobile screenshots captured; farm, soil and mobile visually inspected.
Passed immersive regression after localization. All 11 Node engine tests passed. Device IDs and editable user data remain unchanged; JSON/CSV exports retain their original schema.

## GitHub Pages release verification — 2026-12-02
Repository: https://github.com/milak-web/AquaFarm . Site: https://milak-web.github.io/AquaFarm/ . GitHub Pages main/root build reported built; public HTTP response 200. Executed `python -X utf8 tests/pages_check.py` against the public URL: 3D scene, controller selection, Arabic switching, soil moisture update after simulation, analytics route and no browser page errors passed. Screenshot: github-pages-live.png. All 11 local engine regressions and static packaging passed. Optional workflow was saved as an inactive documentation example because account credential lacked workflow permission; native branch publishing is enabled instead. No credential was written to the repository.

## 1.4 circuit and mobile verification — 2026-12-02
`npm test`: all 11 engine tests pass. `npm run build`: static package includes mobile.css, Wokwi runtime, licenses and new modules.
`python -X utf8 tests/mobile_circuit_check.py`: passed Wokwi custom-element rendering, 12 component visuals, pin-attached wires changing with component movement, component removal/restoration, simulated soil change from potentiometer input, zoom/fit/focus, navigation drawer closure, collapsed details/controls and Hide panels, English/Arabic, no horizontal overflow at 360x800, 390x844, 430x932 and touch landscape 844x390. Actual two-touch events changed circuit zoom. No browser page errors. Desktop and mobile screenshots captured and visually inspected.
`python -X utf8 tests/arabic_check.py`: passed. `python tests/immersive_check.py`: passed after adapting navigation to the new mobile scene selector and explicit return from controller mode. Stable canvas regression remains intact.
These are Chromium viewport/touch emulation checks, not tests on a physical phone. Wokwi visuals are locally bundled and not firmware emulation. No electrical correctness certification, Wokwi firmware execution, arbitrary rewiring or physical deployment was tested.

Public GitHub Pages verification after the 1.4 release: HTTP 200; touch-sized 390x844 layout, Wokwi component/wire rendering, fit/focus, collapsible controls, simulation step, Arabic switch, drawer navigation to analytics, and no horizontal overflow or browser page errors passed. Screenshot: public-mobile-wokwi.png.

1.4.1: `python tests/soil_visual_check.py` passed no-bubble and soil-boundary clipping checks, 384 shading cells, irrigation-driven color/probe changes, disappearing dry cracks, desktop/mobile width and zero browser errors. Dry/wet desktop screenshots visually inspected. All 11 engine tests passed.

1.4.2: Fresh public render of the existing soil fix verified zero bubble ellipses and 384 soil cells. `python tests/cache_release_check.py` passed versioned imports, obsolete cache removal, stored preference preservation, offline reload of a query URL, bubble-free underground rendering, update notice and zero page errors. Soil visual regression and all 11 engine tests also passed.
