from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess,sys,time
server=subprocess.Popen([sys.executable,'-m','http.server','8091','--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,creationflags=subprocess.CREATE_NO_WINDOW)
try:
 time.sleep(.5)
 with sync_playwright() as p:
  b=p.chromium.launch();page=b.new_page(viewport={'width':1500,'height':1000},reduced_motion='reduce');errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto('http://127.0.0.1:8091');page.wait_for_selector('#world-canvas');page.locator('[data-scene=soil]').click();page.wait_for_selector('.soil-cell');assert page.locator('#wet-bulb').count()==0;assert page.locator('.soil-cell').count()==384;assert page.locator('#soil-moisture-layer').get_attribute('clip-path')=='url(#soil-boundary)'
  page.locator('#soil-adjust').fill('5');page.locator('#soil-adjust').dispatch_event('change');page.wait_for_timeout(100);dry=page.locator('.soil-cell').first.evaluate('(e)=>getComputedStyle(e).fill');page.screenshot(path='docs/soil-dry-ground.png')
  page.click('#soil-water');page.wait_for_timeout(100);wet=page.locator('.soil-cell').first.evaluate('(e)=>getComputedStyle(e).fill');assert dry!=wet;assert float(page.locator('#probe-value').text_content().rstrip('%'))>5
  page.locator('#soil-adjust').fill('90');page.locator('#soil-adjust').dispatch_event('change');page.wait_for_timeout(100);page.screenshot(path='docs/soil-wet-ground.png');assert page.locator('#dry-soil-cracks').evaluate('(e)=>Number(getComputedStyle(e).opacity)')<.01;page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(100);page.screenshot(path='docs/soil-ground-mobile.png');assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');assert not errors,errors;b.close();print('PASS clipped soil shading, no ellipse bubble, 384 soil cells, irrigation changes ground and probe, dry cracks fade, desktop/mobile, no errors')
finally:server.terminate();server.wait()
