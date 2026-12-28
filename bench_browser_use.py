# /// script
# requires-python = ">= 3.12"
# dependencies = [
#     "browser-use"
# ]
# ///
from browser_use import Agent

agent = Agent(
    "Download the latest invoice from "
    "https://github.com/account/billing/history"
)

result = agent.run_sync()
print(result.final_result())
