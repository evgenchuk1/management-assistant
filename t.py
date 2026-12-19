import sys
from playwright.sync_api import sync_playwright
url=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome')
    pg=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
    errs=[]
    pg.on('pageerror',lambda e:errs.append('PAGEERR '+str(e)))
    pg.on('console',lambda m:m.type in('error','warning') and errs.append(m.type+' '+m.text))
    pg.goto(url,wait_until='networkidle');pg.wait_for_timeout(4000)
    pg.screenshot(path=sys.argv[2])
    print('\n'.join(errs) or 'no errors')
    # try clicking a tile
    t=pg.locator('text=פגי תוקף').first
    try:
        t.click(timeout=3000);pg.wait_for_timeout(1500);pg.screenshot(path=sys.argv[2].replace('.png','_click.png'));print('clicked')
    except Exception as e: print('click fail',e)
    print('\n'.join(errs[-5:]))
    b.close()
