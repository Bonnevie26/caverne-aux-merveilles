import sys,subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
srv=subprocess.Popen(['python3','-m','http.server','8765','-d','site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
jobs=[a.split('=') for a in sys.argv[1:]]  # name=url=width
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for name,url,w in jobs:
        pg=b.new_page(viewport={'width':int(w),'height':900})
        pg.goto('http://localhost:8765'+url)
        for y in range(14): pg.mouse.wheel(0,600); pg.wait_for_timeout(70)
        pg.wait_for_timeout(700); pg.screenshot(path=f'shot-{name}.png',full_page=True)
        im=Image.open(f'shot-{name}.png'); im.thumbnail((900,7000) if int(w)>500 else (390,12000)); im.convert('RGB').save(f'small-{name}.jpg',quality=72); print(name,im.size)
        pg.close()
    b.close()
finally: srv.kill()
