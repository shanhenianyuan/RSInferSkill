"""Exercise the single-file application without a running server."""
import shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=shutil.which("chromium"))
    page = browser.new_page(viewport={"width": 1440, "height": 940})
    errors = []
    page.on("pageerror", lambda error: errors.append(error))
    page.route("http://localhost/**", lambda route: route.fulfill(
        path=Path(__file__).with_name("index.html"), content_type="text/html"
    ))
    page.goto("http://localhost/")
    assert page.get_by_text("Performance overview").is_visible()
    for i in range(5):
        page.evaluate(f"go({i})")
    for i in range(9):
        page.evaluate(f"run({i}); box.close()")

    for n, expected in enumerate(["Candidate", "Active", "Retired", "Candidate"]):
        state = page.evaluate("""n => {
            add();
            raw.value = JSON.stringify({...demo[1], id: 'test-' + n,
                correct: n !== 2, gpu: n === 3 ? 'GPU B' : 'GPU A'});
            ingest();
            return versions[0].state;
        }""", n)
        assert state == expected
    page.reload()
    assert page.evaluate("real.length === 4 && groups.length === 2")
    page.set_viewport_size({"width": 390, "height": 844})
    for i in range(5):
        assert page.evaluate(f"go({i}); document.body.scrollWidth") <= 390
    assert not errors, errors
    browser.close()
    print("All browser checks passed.")
