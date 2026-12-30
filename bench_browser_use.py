import asyncio

from browser_use import Agent, Browser
from playwright.async_api import async_playwright

domain = "github.com"


async def main():
    browser = Browser(
        live_view=True,
        allowed_domains=[domain],
    )

    await browser.start()

    try:
        async with async_playwright() as p:
            cdp_url = browser.cloud_cdp_url
            assert cdp_url is not None
            pw_browser = await p.chromium.connect_over_cdp(cdp_url)
            try:
                page = pw_browser.contexts[0].pages[0]
                await page.goto(f"https://{domain}")
                await asyncio.to_thread(input, "Press Enter after logged in.")
            finally:
                await pw_browser.close()

        agent = Agent(
            "Download the latest invoice from "
            "https://github.com/account/billing/history",
            browser=browser,
            workspace="./output",
        )

        result = await agent.run()
        print(result.final_result())
        print(result.downloads)
    finally:
        await browser.stop()


asyncio.run(main())
