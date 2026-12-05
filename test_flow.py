import asyncio, json, os, sys
from playwright.async_api import async_playwright

BASE = "http://127.0.0.1:8765"
SHOTS = "/workspace/projects/morning3-app/shots"

async def main():
    os.makedirs(SHOTS, exist_ok=True)
    log = {}
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                  locale="ko-KR")
        pg = await ctx.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("console", lambda m: errs.append("console:" + m.text) if m.type == "error" else None)
        await pg.goto(BASE + "/", wait_until="load")
        await pg.wait_for_timeout(400)
        log["intro_visible"] = await pg.locator("#sheet").is_visible()
        await pg.screenshot(path=f"{SHOTS}/01_today_intro.png")
        await pg.click("text=확인하고 시작하기")
        await pg.wait_for_timeout(250)
        log["intro_after_click"] = await pg.locator("#sheet").is_visible()
        log["progress_before"] = await pg.locator("#progTxt").inner_text()
        log["cards"] = await pg.locator(".card").count()
        await pg.screenshot(path=f"{SHOTS}/02_today.png", full_page=True)

        # 문항 열기 + 답 선택
        await pg.locator(".card").first.click()
        await pg.wait_for_timeout(200)
        log["lock_text"] = await pg.locator(".lock").inner_text()
        log["result_before_answer"] = await pg.locator(".axis").count()
        log["submit_disabled"] = await pg.locator("#submit").is_disabled()
        await pg.screenshot(path=f"{SHOTS}/03_question.png", full_page=True)

        await pg.locator(".opt").nth(1).click()
        await pg.wait_for_timeout(150)
        log["selected"] = await pg.locator('.opt[aria-pressed="true"]').count()
        await pg.locator("#submit").click()
        await pg.wait_for_timeout(350)
        log["axes"] = await pg.locator(".axis").count()
        log["axis_names"] = await pg.locator(".axis-h b").all_inner_texts()
        log["axis_n"] = await pg.locator(".axis-h span").all_inner_texts()
        log["mine"] = await pg.locator(".mine").inner_text()
        log["mine_rows"] = await pg.locator(".row.mine-row").count()
        log["notice"] = await pg.locator(".notice").first.inner_text()
        await pg.screenshot(path=f"{SHOTS}/04_result.png", full_page=True)

        # 문항 2,3 답하기
        await pg.click("text=다음 문항으로")
        await pg.locator(".opt").first.click()
        await pg.locator("#submit").click()
        await pg.wait_for_timeout(200)
        await pg.click("text=다음 문항으로")
        await pg.locator(".opt").nth(2).click()
        await pg.locator("#submit").click()
        await pg.wait_for_timeout(250)
        log["progress_after"] = await pg.locator("#progTxt").inner_text()

        # 설정 저장
        await pg.click("#navSet")
        await pg.wait_for_timeout(200)
        await pg.select_option("#fAge", "50대")
        await pg.fill("#fRegion", "전북 전주시")
        await pg.fill("#fSchool", "새들초등학교")
        await pg.click("text=저장하기")
        await pg.wait_for_timeout(250)
        await pg.screenshot(path=f"{SHOTS}/05_settings.png", full_page=True)
        log["saved_values"] = await pg.evaluate(
            "Object.fromEntries(Object.entries(localStorage).filter(([k])=>k.startsWith('m3.')).sort())")

        # 새로고침 후 유지 + 축 이름 반영
        await pg.reload(wait_until="load")
        await pg.wait_for_timeout(300)
        log["progress_after_reload"] = await pg.locator("#progTxt").inner_text()
        await pg.locator(".card").first.click()
        await pg.wait_for_timeout(200)
        await pg.click("text=이미 답한 문항 · 결과 보기")
        await pg.wait_for_timeout(250)
        log["axis_names_after_profile"] = await pg.locator(".axis-h b").all_inner_texts()

        # 지난 문항
        await pg.click("#navPast")
        await pg.wait_for_timeout(250)
        log["days"] = await pg.locator(".day").count()
        await pg.screenshot(path=f"{SHOTS}/06_past.png", full_page=True)

        # 오프라인
        await ctx.set_offline(True)
        await pg.reload(wait_until="load")
        await pg.wait_for_timeout(500)
        log["offline_brand"] = await pg.locator(".brand").inner_text()
        await pg.screenshot(path=f"{SHOTS}/07_offline.png")
        await ctx.set_offline(False)

        log["errors"] = errs
        # 리소스 응답
        for path in ["index.html", "manifest.json", "sw.js", "icons/icon-192.png", "icons/icon-512.png",
                     "icons/icon-maskable-512.png"]:
            r = await ctx.request.get(BASE + "/" + path)
            log["http_" + path] = r.status
        await b.close()
    print(json.dumps(log, ensure_ascii=False, indent=1))

asyncio.run(main())
