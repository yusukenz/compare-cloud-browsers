# /// script
# requires-python = ">= 3.12"
# dependencies = [
#     "browser-use-sdk"
# ]
# ///
from browser_use_sdk.v4 import BrowserUse


with BrowserUse() as client:
    runs = client.runs
    run = runs.create(
        "Find the top Hacker News story"
    )
    done = runs.wait_for_completion(run.id)
    print(done.status.value)
    print(done.result or done.error)
