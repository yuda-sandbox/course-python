import pandas as pd
import time
from bs4 import BeautifulSoup
from selenium import webdriver

# open browser
driver = webdriver.Chrome()

# open url
url = "https://www.tokopedia.com/search?st=&q=iPhone&srp_component_id=02.01.00.00&srp_page_id=&srp_page_title=&navsource="
driver.get(url)

# Automatically scroll the page
scroll_pause_time = 2  # Pause between each scroll
screen_height = driver.execute_script(
    "return window.screen.height;")  # Browser window height
i = 1
while True:
    # Scroll down
    driver.execute_script(f"window.scrollTo(0, {screen_height * i});")
    i += 1
    time.sleep(scroll_pause_time)

    # Check if reaching the end of the page
    scroll_height = driver.execute_script("return document.body.scrollHeight;")
    if screen_height * i > scroll_height:
        break

# extract page HTML
html = driver.page_source

# parse HTML as Object
soup = BeautifulSoup(html, "html.parser")


def extractText(el):
    if el != None:
        return el.get_text()

    return None


def extarctAttribute(el, attrName):
    if el != None:
        return el[attrName]

    return None


data = {
    "product_name": [],
    "product_img": [],
    "price": [],
    "discount_pct": [],
    "seller_location": [],
    "product_rating": [],
    "unit_sold": [],
}

# scrape each product element
for el in soup.find_all("div", {"class": "gG1uA844gIiB2+C3QWiaKA=="}):
    # in each product, find each product attributes element
    nameEl = el.find("div", {"class": "SzILjt4fxHUFNVT48ZPhHA=="})  # name
    imageEl = el.find("img", {"alt": "product-image"})  # image
    priceEl = el.find("div", {"class": "urMOIDHH7I0Iy1Dv2oFaNw=="})  # price
    discountEl = el.find(
        "div", {"class": "aCRo0qnx2GsSF-ZjudD6Kw=="})  # discount
    locationEl = el.find(
        "span", {"class": "gxi+fsEljOjqhjSKqjE+sw== flip"})  # location
    ratingEl = el.find(
        "span", {"class": "_2NfJxPu4JC-55aCJ8bEsyw=="})  # rating
    soldEl = el.find(
        "span", {"class": "u6SfjDD2WiBlNW7zHmzRhQ=="})  # unit sold

    # extract each data
    data["product_name"].append(extractText(nameEl))
    data["product_img"].append(extarctAttribute(imageEl, "src"))
    data["price"].append(extractText(priceEl))
    data["discount_pct"].append(extractText(discountEl))
    data["seller_location"].append(extractText(locationEl))
    data["product_rating"].append(extractText(ratingEl))
    data["unit_sold"].append(extractText(soldEl))

# convert extracted data to DataFrame and then to CSV
df = pd.DataFrame(data)
df.to_csv("result.csv", index=False)
