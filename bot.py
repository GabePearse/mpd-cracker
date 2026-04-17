from playwright.sync_api import sync_playwright
import random

EXTENSION_PATH = "C:\\Users\\gabe\\Downloads\\WidevineProxy2-main"
EXTENSION_ID = "lockbjcdgmlfcibelaolppokpokiilel"

url = "EXAMPLE_URL.COM"

commands = []

with sync_playwright() as p:
    browser = p.chromium.connect_over_cdp("http://127.0.0.1:9222")
    context = browser.contexts[0]   
    popup_page = None
    nav_page = None

    for page in context.pages:
        if page.url.startswith("chrome-extension://"):
            popup_page = page
        elif page.url.startswith(url):
            nav_page = page
    
    for i in range(108):        
        nav_page.goto(f"{url}video-{i+1}/")
        
        popup_page.wait_for_selector('.toggleButton').click()

        #Await user input
        print("Awaiting User input")
        popup_page.wait_for_selector('#command')
        popup_page.wait_for_function(
            "document.querySelector('#command') && document.querySelector('#command').value.trim() !== ''"
        )

        #Getting Value
        value = popup_page.eval_on_selector("#command", "el => el.value")
        modified = value.strip()[:-3] + "mp4"
        modified += " -sv best -sa best"
        print(modified)
        commands.append(modified)

        #Press Clear
        print("Pressing Clear")
        button = popup_page.wait_for_selector('#clear')
        button.click()

with open("commands.txt", "w", encoding="utf-8") as f:
    for cmd in commands:
        f.write(cmd + "\n")