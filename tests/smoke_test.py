"""Morning PT smoke test.

Opens the app in a phone-sized headless browser and checks the things that
have broken before. Run locally with:

    pip install playwright && python -m playwright install chromium
    python tests/smoke_test.py
"""
import asyncio
import json
import pathlib
import sys
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = (ROOT / "index.html").as_uri()
failures = []


def check(ok, msg):
    print(("PASS  " if ok else "FAIL  ") + msg)
    if not ok:
        failures.append(msg)


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        ctx = await browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
        page = await ctx.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        await page.clock.install()
        await page.goto(URL)
        await page.clock.run_for(500)

        # Rest/walk day: every "train anyway" link must be tappable (regression)
        rest = await ctx.new_page()
        await rest.clock.install(time="2026-12-12T07:00:00")  # a Saturday
        await rest.goto(URL)
        await rest.clock.run_for(300)
        for pick, title in [("core", "Core & Mobility"), ("easy", "Easy Morning")]:
            await rest.evaluate("todayChoice=null; render()")
            try:
                await rest.click(f'#hero-sub [data-pick={pick}]', timeout=2000)
                got = await rest.text_content("#hero-title")
            except Exception as e:
                got = f"not tappable ({type(e).__name__})"
            check(got == title, f"Rest day '{title}' link opens that workout (got: {got})")
        await rest.close()

        # Basic render
        check(await page.is_visible("#hero-start") or await page.is_visible("#hero-title"), "Today screen renders")
        check(await page.locator("#wk-list [data-w]").count() == 3, "Three workouts listed")

        # Full workout lasts exactly 5s get-ready + 15:00
        await page.evaluate("startWorkout('standard')")
        await page.clock.run_for(5000 + 899_000)
        check(await page.evaluate("!!S"), "Still running 1 second before 15:00")
        await page.clock.run_for(1500)
        check(not await page.evaluate("!!S"), "Finished right at 15:00")
        check(await page.evaluate("hist.length") == 1, "Finished workout saved to history")
        check(await page.is_visible("#done"), "Mission complete screen shows")

        # Skip after finishing must not add history or throw
        await page.evaluate("document.getElementById('runSkip').click()")
        check(await page.evaluate("hist.length") == 1, "Skip after finish is harmless")
        await page.click("#doneOk")

        # Completed days must not cover the screen (regression)
        await page.click(".tab[data-v=progress]")
        cell = page.locator(".cal .c.done").first
        pos = await cell.evaluate("e => getComputedStyle(e).position")
        check(pos != "fixed", "Completed calendar day stays inside the calendar")

        # Skipping through a whole workout ends it cleanly
        await page.evaluate("startWorkout('easy')")
        for _ in range(40):
            if not await page.evaluate("!!S"):
                break
            await page.evaluate("document.getElementById('runSkip').click()")
        check(not await page.evaluate("!!S"), "Skipping through every interval ends the workout")

        # Bad saved data must not crash the app
        await page.evaluate("localStorage.setItem('mpt.history','not json')")
        await page.reload()
        await page.clock.run_for(500)
        check(await page.evaluate("Array.isArray(hist) && hist.length === 0"), "Corrupt saved history is ignored")

        # Fuel tab: macro formulas match the video (178 lbs -> 1,602 / 142 / 53 / 22 / 134)
        await page.click(".tab[data-v=fuel]")
        await page.fill("#bw", "178")
        await page.click("#goal [data-v=lose]")
        vals = await page.eval_on_selector_all("#macros .v", "els => els.map(e => e.firstChild.textContent)")
        check(vals == ["1,602", "142", "53", "22", "134"], f"Macro targets at 178 lbs (got {vals})")
        await page.fill("#bw", "150")
        check("low target" in (await page.text_content("#macro-note")), "Low-calorie warning shows under 1,500 cal")
        await page.fill("#bw", "178")

        # Water tracker: add, remove, survives reload
        await page.evaluate("water = {}; saveWater(); renderWater()")
        for _ in range(3):
            await page.click("#v-fuel .addbtn")
        await page.click("#v-fuel [data-water='-1']")
        check(await page.evaluate("waterToday()") == 2, "Water +3 then -1 = 2 cups")
        await page.reload()
        await page.clock.run_for(500)
        check(await page.evaluate("waterToday()") == 2, "Water count survives reload")
        check(await page.input_value("#bw") == "178", "Body weight is remembered")

        # What's new card: hidden for brand-new users, shown once for returning users
        fresh = await ctx.new_page()
        await fresh.goto(URL)
        await fresh.evaluate("localStorage.clear()")
        await fresh.reload()
        await fresh.wait_for_timeout(1200)
        check(not await fresh.is_visible("#newsOk"), "What's new stays hidden for a brand-new user")
        await fresh.evaluate("localStorage.removeItem('mpt.seenVersion'); localStorage.setItem('mpt.history', JSON.stringify([{d:'2026-12-01',w:'standard',m:15}]))")
        await fresh.reload()
        await fresh.wait_for_timeout(1200)
        check(await fresh.is_visible("#newsOk"), "What's new shows for a returning user after an update")
        await fresh.click("#newsOk")
        await fresh.reload()
        await fresh.wait_for_timeout(1200)
        check(not await fresh.is_visible("#newsOk"), "What's new shows only once")
        latest = await fresh.evaluate("WHATS_NEW[0].v")
        check(latest == await fresh.evaluate("APP_VERSION"), "What's new entry matches APP_VERSION")
        await fresh.close()

        # Share message mentions the current features
        src = (ROOT / "index.html").read_text()
        check("daily nutrition targets and a water tracker" in src, "Share message mentions nutrition and water")

        # Manifest and icons
        manifest = json.loads((ROOT / "manifest.json").read_text())
        for icon in manifest["icons"]:
            check((ROOT / icon["src"]).exists(), f"Icon file exists: {icon['src']}")
        sw = (ROOT / "service-worker.js").read_text()
        for path in ['"./index.html"', '"./icons/icon-192.png"']:
            check(path in sw, f"Service worker saves {path} for offline use")

        check(not errors, "No JavaScript errors" + (": " + "; ".join(errors) if errors else ""))
        await browser.close()


asyncio.run(main())
print(f"\n{len(failures)} failure(s)")
sys.exit(1 if failures else 0)
