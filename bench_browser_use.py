# /// script
# requires-python = ">= 3.12"
# dependencies = [
#     "browser-use"
# ]
# ///
import asyncio
from pathlib import Path
from browser_use import Agent, Browser

async def main():
    browser = Browser(
        "chromium",
        headless=False,
        user_data_dir=str(Path.home() / ".browser-use-github"),
        allowed_domains=["github.com"],
    )

    await browser.start()

    try:
        await asyncio.to_thread(
            input, "GitHubにログインしたらEnterを押してください"
        )

        agent = Agent(
            "Download the latest invoice from "
            "https://github.com/account/billing/history",
            browser=browser,
        )

        result = await agent.run()
        print(result.final_result())
    finally:
        await browser.stop()

asyncio.run(main())
