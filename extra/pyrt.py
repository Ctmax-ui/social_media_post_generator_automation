from playwright.sync_api import sync_playwright

DOWNLOAD_IMAGE_PATH = "./data/image"

with sync_playwright() as p:
    # browser = p.chromium.launch(headless=False, timeout=None)
    context = p.chromium.launch_persistent_context(
        user_data_dir="main_profile",
        headless=False,
        timeout=None
    )
    # context = browser.new_context()
    
    page = context.new_page()

    def handle_response(response):
        if "api" in response.url:
            print(response.url)
            print(response.status)

    page.on("response", handle_response)

    page.goto("https://demo-floverse.eeratech.com")

    # page.wait_for_load_state("networkidle")
    page.screenshot(path=f"{DOWNLOAD_IMAGE_PATH}/before.png")
    page.mouse.move(100, 100)
    page.mouse.down()
    page.mouse.move(400, 400)
    page.mouse.up()
    page.screenshot(path=f"{DOWNLOAD_IMAGE_PATH}/after.png")


    # page.locator("text=Start Now").wait_for()

    # page.click("text=Start Now")
    # page.locator("text=Start Now").click()
    # page.get_by_text("Start Now").click()
    page.get_by_role("button", name="Start Now").click()

    page.get_by_role("textbox", name="Email").fill("debjeet.biswas@eeratech.com")
    page.get_by_role("textbox", name="Password").fill("admin@123")

    # page.get_by_role("button", name="Login").wait_for()
    page.get_by_role("button", name="Login").click()

    print('tg')


    page.screenshot(
        path=f"{DOWNLOAD_IMAGE_PATH}/full.png",
        full_page=True
    )

    input("Press Enter...")