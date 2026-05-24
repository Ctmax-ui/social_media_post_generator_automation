from playwright.sync_api import sync_playwright

def run_loging_flow():
    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir=r"C:\playwright-profile",
            channel="chrome",
            headless=False,

            no_viewport=True,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--start-maximized"
            ],
        )
        

        page = context.new_page()

        def handle_response(response):
            if "api" in response.url:
                print(response.url)
                print(response.status)

        page.on("response", handle_response)

        page.goto("https://chatgpt.com/", wait_until="domcontentloaded")

        login_btn = page.get_by_test_id('login-button')
        if login_btn.is_visible():
            print("Login button is visible, clicking...\nUser needs to login in their chatgpt account.")
            login_btn.click()
        else:
            print('User Logged into chatgpt.')







        input("Press Enter to close...")
