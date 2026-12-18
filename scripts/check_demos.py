"""Run from the portfolio root with python scripts/check_demos.py.

Install the browser with python -m pip install playwright and
python -m playwright install chromium. All fixtures stay on localhost.
"""
import json
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from playwright.sync_api import sync_playwright

from build_demos import DOCS, PROJECTS


def exercise(p, key):
    def content(id):
        return p.locator('#' + id).inner_text()
    if key == 'handover':
        assert '315' in content('range')
        p.click('#next')
        assert '9–16' in content('range')
        p.select_option('#filter', 'Overdue')
        assert '153 records' in content('range'), content('range')
        p.select_option('#site', 'Oshawa demo depot')
        assert '41 records' in content('range')
        p.fill('#search', 'wo-1042')
        assert 'WO-1042' in content('orders')
        p.click('#close')
        assert 'needs' in content('msg')
        p.fill('#owner', 'Day crew')
        p.fill('#proof', 'DEMO-42')
        p.click('#close')
        assert 'No matches' in content('range') and 'DEMO-42' in content('history')
        p.select_option('#filter', 'Closed')
        assert 'Day crew' in content('orders')
        p.click('#reset')
        assert 'No matches' in content('range')
    elif key == 'soccer':
        p.fill('#name', 'CB')
        p.click('#add')
        p.locator('#field').press('ArrowRight')
        assert p.get_attribute('#cursor', 'cx') == '95'
        p.click('#save')
        with p.expect_download() as d:
            p.click('#export')
        log = json.loads(d.value.path().read_text())
        assert len(log['rows']) == 1
    
        def upload():
            p.set_input_files('#file', {'name': 'session.json', 'mimeType': 'application/json', 'buffer': json.dumps(log).encode()})
        upload()
        p.wait_for_function("document.querySelector('#player').length===3")
        assert 'CB (2)' in content('importStatus')
        p.click('#undo')
        p.reload()
        p.select_option('#player', '0')
        assert p.locator('#dots circle').count() == 1
        log['rows'][0]['x'] = 500
        upload()
        p.wait_for_function("document.querySelector('#importStatus').textContent.includes('No records')")
        assert p.locator('#player option').count() == 3
        p.select_option('#player', '')
        assert p.locator('#save').is_disabled()
    elif key == 'electricity':
        assert '17,541' in content('stats')
        for n in range(1, 9):
            p.select_option('#q', index=n)
            assert 'MW' in content('comparison')
    elif key == 'digits':
        p.click('#example')
        assert '7' in content('guess'), content('guess')
        p.click('#clear')
        p.locator('#cut').press('Home')
    elif key == 'iris':
        x = content('prediction')
        p.click('#units')
        assert x != content('prediction')
    elif key == 'retail':
        x = content('rows')
        p.click('#refill')
        assert x != content('rows')
    elif key == 'bikes':
        p.select_option('#day', index=2)
        p.locator('[aria-label="Hour 5"]').click()
        assert content('detail')
    else:
        target = 'local' if key == 'housing' else 'fold'
        x = content(target)
        p.select_option('select', index=1)
        assert x != content(target), key


def check(browser, base, width):
    page = browser.new_page(viewport={"width": width, "height": 900})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(base + "index.html")
    fits = "document.documentElement.scrollWidth <= document.documentElement.clientWidth"
    assert page.evaluate(fits), width
    links = page.locator('a[href$=".html"]').evaluate_all("links => links.map(a => a.getAttribute('href'))")
    assert sorted(links) == sorted(f"{key}.html" for key in PROJECTS)
    for key in PROJECTS:
        page.goto(base + key + ".html")
        assert page.evaluate(fits), (key, width)
        assert page.locator('a[href="index.html"]').count() == 1
        exercise(page, key)
        assert not errors, (key, errors)
        print(width, key, "passed")
    page.close()


if __name__ == "__main__":
    handler = partial(SimpleHTTPRequestHandler, directory=str(DOCS))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, sync_playwright() as playwright:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            browser = playwright.chromium.launch()
            for width in (390, 1280):
                check(browser, f"http://127.0.0.1:{server.server_port}/", width)
            browser.close()
        finally:
            server.shutdown()
