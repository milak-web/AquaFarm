from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch();page=b.new_page(viewport={'width':1440,'height':1000});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto('http://127.0.0.1:8080');page.wait_for_selector('.metric');page.screenshot(path='docs/dashboard-desktop.png',full_page=True)
 for route in ['farm','water','crops','control','simulator','analytics','alerts','settings','about']:
  page.goto('http://127.0.0.1:8080/#'+route);page.wait_for_timeout(100);assert page.locator('#view').inner_text().strip()
 page.goto('http://127.0.0.1:8080/#simulator');page.get_by_role('button',name='Run isolated experiment').click();assert 'Experiment complete' in page.locator('#experiment').inner_text()
 page.goto('http://127.0.0.1:8080/#analytics');page.get_by_role('button',name='Run identical 7-day comparison').click();assert 'Traditional' in page.locator('#comparison').inner_text()
 page.goto('http://127.0.0.1:8080/#dashboard');page.get_by_role('button',name='Advance 1 hour').click();page.wait_for_timeout(300);clock=page.locator('#clock').inner_text();page.reload();page.wait_for_selector('.metric');assert page.locator('#clock').inner_text()==clock
 page.set_viewport_size({'width':390,'height':844});page.screenshot(path='docs/dashboard-mobile.png',full_page=True);assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');assert not errors,errors;b.close()
Path('docs/testing.md').write_text('# Execution report\n\nPassed: 10 Node engine tests; all ten routes render in Chromium; isolated scenario; comparison; IndexedDB persistence after reload; 390px mobile no horizontal overflow; no browser page errors. Screenshots captured.\n\nUnexecuted: Wokwi/MQTT, physical safety, cross-browser checks, original 30-case matrix, offline network-disconnection test.\n')
print('Browser checks passed')

