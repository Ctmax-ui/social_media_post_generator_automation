import json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

options = webdriver.ChromeOptions()

# optional
# options.add_argument("--start-maximized")
options.set_capability("goog:loggingPrefs", {
    "performance": "ALL"
})

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

# enable network tracking
driver.execute_cdp_cmd("Network.enable", {})

driver.get("https://example.com")

logs = driver.get_log("performance")

for log in logs:
    message = json.loads(log["message"])

    try:
        method = message["message"]["method"]

        if method == "Network.responseReceived":
            params = message["message"]["params"]

            print(params["response"]["url"])

    except:
        pass