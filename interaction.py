from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(channel="msedge",headless=True)
 for mobile in [False,True]:
  page=b.new_page(viewport={"width":390 if mobile else 1350,"height":844 if mobile else 820},has_touch=mobile,is_mobile=mobile)
  page.set_default_timeout(5000)
  page.goto(Path("天竺图志.html").absolute().as_uri())
  def click(s):
   (page.locator(s).tap if mobile else page.locator(s).click)()
  click('#names [data-k="ben"]')
  assert page.inner_text('#title')=='孟加拉苏丹国'
  click('#all')
  assert '三角洲' in page.inner_text('#story')
  click('#next')
  assert '1530' in page.inner_text('#year')
  click('#now')
  click('[data-other="mug"]')
  assert '巴布尔' in page.inner_text('#story')
  click('#info');click('#close')
  click('#play');page.wait_for_timeout(3800);click('#play')
  assert '1600' in page.inner_text('#year')
  assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth")
  page.locator('#range').press('Home')
  assert '500' in page.inner_text('#year')
  page.locator('#range').press('End')
  assert '2010' in page.inner_text('#year')
  print(mobile,'OK')
 b.close()
