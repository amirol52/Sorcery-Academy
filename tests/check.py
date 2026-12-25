"""Run with python tests/check.py after installing Playwright and Chromium."""
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

tests = Path(__file__).resolve().parent
page = tests.parent / 'assets/index.html'
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
    tab = browser.new_page(viewport={'width':844,'height':390})
    errors = []
    tab.on('pageerror', lambda e: errors.append(str(e)))
    tab.on('dialog', lambda d: d.accept(d.default_value or ''))
    tab.goto(page.as_uri())
    assert tab.locator('#brand198 img').evaluate('img=>img.naturalWidth>0')
    assert tab.locator('#leftDeck option').count() == 13
    assert tab.locator('#rightDeck option').count() == 13
    tab.select_option('#leftDeck', '8')
    tab.select_option('#rightDeck', '12')
    for width, height in [(390,844),(568,320),(844,390)]:
        tab.set_viewport_size({'width':width, 'height':height})
        assert tab.input_value('#leftDeck') == '8'
        assert tab.input_value('#rightDeck') == '12'
        if width > height:
            a, b = [tab.locator(s).bounding_box() for s in ('#leftPic','#rightPic')]
            assert a['x']+a['width'] < b['x'] and abs(a['y']-b['y']) < 2
    tab.click('#work')
    tab.click('#workshop>button')
    tab.click('#startGame')
    assert tab.locator('#match').is_visible()
    print('Home, rotation, workshop and duel start passed.')
    # Expose controlled scenarios in memory only. No test code ships in the APK.
    marker = 'function* actionAI()'
    src = page.read_text('utf-8')
    assert src.count(marker) == 1
    src = src.replace(marker, (tests/'collection.js').read_text('utf-8')+'\n'+marker)
    tab.route('**/index.html', lambda route:route.fulfill(body=src,content_type='text/html'))
    tab.reload()
    names = json.loads((tests/'cards.json').read_text('utf-8'))
    for ai in (True,False):
        for name in names:
            assert tab.evaluate('x=>bench(...x)',[name,ai]), (name, ai)
        print(len(names), 'Collection checks passed, AI =', ai)
    assert not errors, errors
    browser.close()
