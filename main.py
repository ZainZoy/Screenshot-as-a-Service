from fastapi import FastAPI, Query
from playwright.async_api import async_playwright

app = FastAPI()

@app.get("/screenshot")
async def screenshot(url: str = Query(...), width: int = 1280):
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": width, "height": 800})
        await page.goto(url)
        screenshot_bytes = await page.screenshot()
        await browser.close()
        return Response(content=screenshot_bytes, media_type="image/png")