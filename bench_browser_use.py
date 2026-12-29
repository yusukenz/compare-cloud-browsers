import asyncio
import os
from browser_use import Agent, Browser


async def main():
    browser = Browser(
        live_view=True,
        allowed_domains=["github.com"],
    )

    await browser.start()

    try:
        await asyncio.to_thread(input, "GitHubにログインしたらEnterを押してください")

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
