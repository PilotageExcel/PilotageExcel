# Usage : python3 controle.py slug1 slug2 ... (captures dans /tmp)
from playwright.sync_api import sync_playwright
import sys,os,subprocess,time,atexit
sv=subprocess.Popen([sys.executable,"-m","http.server","8099"],cwd=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","site"),stdout=-3,stderr=-3);atexit.register(sv.kill);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for n,w in(('d',1200),('m',390)):
        g=b.new_context(viewport={'width':w,'height':850}).new_page()
        for f in sys.argv[1:]:
            g.goto(f'http://localhost:8099/blog-{f}.html',wait_until='domcontentloaded');g.wait_for_timeout(500)
            if g.locator('[data-choice=no]').count():g.click('[data-choice=no]')
            g.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')");g.wait_for_timeout(700)
            print(n,f,'debord',g.evaluate('document.documentElement.scrollWidth-innerWidth'),'img ko',g.evaluate("[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)"))
            g.screenshot(path=f'/tmp/{n}-{f}.png',full_page=True)
    b.close()
