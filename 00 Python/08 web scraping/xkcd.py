from playwright.sync_api import sync_playwright


def main():

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://www.xkcd.com")

        heading = page.locator("#ctitle").text_content()
        print(heading)
        
        page.locator("div#comic > img").screenshot(path=f"{heading}.png")
        page.screenshot(path="screenshot.png", full_page=True)

        
        input("press key to close down the browser")
        browser.close()



if __name__ == "__main__":
    main()