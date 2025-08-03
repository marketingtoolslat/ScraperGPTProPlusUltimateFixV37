from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from playwright.sync_api import sync_playwright

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
        <body>
            <h1>🕵️ ScraperGPT Pro++</h1>
            <form action="/scrape" method="post">
                <input name="url" type="text" placeholder="Enter Facebook Ads Library URL" style="width:400px">
                <button type="submit">Scrapear</button>
            </form>
        </body>
    </html>
    """

@app.post("/scrape")
def scrape(url: str = Form(...)):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)
        page.wait_for_timeout(5000)
        content = page.content()
        browser.close()
        return {"html": content}
