import asyncio

from playwright.async_api import Page


async def login(page: Page, domain: str):
    await page.goto(f"https://{domain}")

    await asyncio.to_thread(input, f"Press Enter after logged in to {domain}.")
