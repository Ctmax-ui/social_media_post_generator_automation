import json
import time
from playwright.sync_api import sync_playwright

from prompts.chatgpt import PROMPT_ONE

def run_chat_flow():
    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir=r"C:\playwright-profile",
            channel="chrome",
            headless=True,

            no_viewport=True,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--start-maximized"
            ],
        )
        

        page = context.new_page()

        def handle_response(response):
            # if "api" in response.url:
            #     print(response.url)
            #     print(response.status)

            if "backend-api" in response.url:
                print(response.url)
                print(response.status)
                print(response.text())

        # page.on("response", handle_response)

        page.goto("https://chatgpt.com/", wait_until="domcontentloaded")

        login_btn = page.get_by_test_id('login-button')
        if login_btn.is_visible():
            print("Login button is visible, clicking...\nUser needs to login in their chatgpt account.")
            login_btn.click()
        else:
            print('User Logged into chatgpt.')


        box = page.locator("#prompt-textarea")
        if box:
            box.click()
            box.fill(PROMPT_ONE or "hello")

            page.click("#composer-submit-button")

            page.wait_for_selector(
                "div[data-message-author-role='assistant']",
                timeout=60000
            )

            page.wait_for_function("""
            () => {
                const el = document.querySelector(
                    "div[data-message-author-role='assistant']:last-child"
                );
                return el && el.innerText.length > 0;
            }
            """)

            # page.wait_for_selector("button[aria-label='Stop generating']", state="hidden", timeout=60000)
            # page.wait_for_timeout(3000)  # small buffer
            # text = page.locator("div[data-message-author-role='assistant']").last.inner_text()
            # print("Assistant response:\n", text)

            text = get_final_assistant_message(page)
            # print("Assistant response:\n", text)

            parsed = json.loads(text)  # validate JSON

            print("Parsed JSON:\n", json.dumps(parsed, indent=2))

            with open("output.json", "w", encoding="utf-8") as f:
                json.dump(parsed, f, indent=2, ensure_ascii=False)


        input("Press Enter to close...")


import time

def get_final_assistant_message(page, timeout=60):
    locator = page.locator("div[data-message-author-role='assistant']").last

    last_text = ""
    stable_rounds = 0
    start = time.time()

    while time.time() - start < timeout:
        try:
            text = locator.inner_text().strip()
        except:
            text = ""

        # detect stability
        if text == last_text and text != "":
            stable_rounds += 1
        else:
            stable_rounds = 0
            last_text = text

        # require stability for ~2 seconds
        if stable_rounds >= 4:
            return text

        time.sleep(0.5)

    return last_text