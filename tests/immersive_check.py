from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch();page=b.new_page(viewport={'width':1600,'height':1000});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto('http://127.0.0.1:8080');page.wait_for_selector('#world-canvas');page.wait_for_timeout(800)
 page.evaluate('window.originalCanvas=document.querySelector("canvas");window.contextLoss=0;originalCanvas.addEventListener("webglcontextlost",()=>window.contextLoss++)')
 page.get_by_role('button',name='Run time',exact=True).click();page.wait_for_timeout(4200);page.get_by_role('button',name='Pause time',exact=True).click();assert page.evaluate('originalCanvas===document.querySelector("canvas") && contextLoss===0')
 for name in ['Reservoir','Crop rows','Pipes & pump','Controller','Whole farm']:
  if not page.get_by_role('button',name=name,exact=True).is_visible():page.locator('[data-scene=farm]').click()
  page.get_by_role('button',name=name,exact=True).click();page.wait_for_timeout(150)
 page.locator('#world-canvas').hover(position={'x':600,'y':400});page.mouse.wheel(0,-200);page.mouse.move(600,400);page.mouse.down();page.mouse.move(700,440,steps=15);page.mouse.up()
 page.get_by_role('button',name='Beneath the soil').click();page.wait_for_timeout(400);assert page.locator('#soil-scene').is_visible();before=page.locator('#probe-value').text_content();page.get_by_role('button',name='Simulate 1 hour').click();page.wait_for_timeout(300);after=page.locator('#probe-value').text_content();assert before!=after,(before,after);assert page.evaluate('originalCanvas===document.querySelector("canvas")')
 dry=float(page.locator('#probe-value').text_content().rstrip('%'));page.get_by_role('button',name='Irrigate this zone').click();page.wait_for_timeout(300);assert float(page.locator('#probe-value').text_content().rstrip('%'))>dry;page.screenshot(path='docs/soil-cutaway.png');page.get_by_role('button',name='Emergency stop',exact=True).click();page.wait_for_timeout(200);page.get_by_role('button',name='Simulate 1 hour').click();page.wait_for_timeout(200);assert 'DRYING' in page.locator('#soil-phase').inner_text();assert not page.locator('#soil-scene').evaluate('(e)=>e.classList.contains("watering")')
 page.select_option('#soil-zone','b');assert page.locator('#probe-value').text_content();page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(300);page.screenshot(path='docs/soil-mobile.png');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
 page.select_option('#mobile-scene','farm');page.wait_for_timeout(200);assert page.locator('#world-canvas').is_visible();assert not errors,errors
 b.close()
print('PASS: stable canvas over 4 running ticks, no lost contexts, five presets, orbit/zoom, soil updates, stopped irrigation/drying, zone selection, mobile width, no page errors')


