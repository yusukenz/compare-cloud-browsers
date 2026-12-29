# /// script
# requires-python = ">= 3.12"
# dependencies = [
#     "browser-use"
# ]
# ///
import os
import asyncio
from pathlib import Path
from browser_use import Agent, Browser

async def main():
    browser = Browser(
        cloud_profile_id=os.environ["BROWSER_USE_PROFILE_ID"],
        live_view=True,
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
            workspace="./output",
        )

        result = await agent.run()
        print(result.final_result())
        print(result.downloads)
    finally:
        await browser.stop()

asyncio.run(main())
