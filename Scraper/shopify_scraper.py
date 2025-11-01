import requests

def scrape_shopify_products(shop_url):
    # Make sure the URL is properly formatted
    if not shop_url.startswith("http"):
        shop_url = "https://" + shop_url

    if shop_url.endswith("/"):
        shop_url = shop_url[:-1]

    page = 1
    all_products = []

    print(f"Scraping products from: {shop_url}")

    while True:
        url = f"{shop_url}/products.json?page={page}"
        response = requests.get(url)

        # Stop if no more pages
        if response.status_code != 200:
            print(f"Request failed at page {page} (status {response.status_code})")
            break

        data = response.json() # Parse body as JSON instead of HTML
        products = data.get("products", []) # Products is a list of dicts, get to prevent crashing
        if not products:
            break

        for p in products:
            product = {  # Only get first variant
                "title": p["title"],
                "price": p["variants"][0]["price"] if p.get("variants") else None,
                "url": f"{shop_url}/products/{p['handle']}",
                "image": p["images"][0]["src"] if p["images"] else None,
            }
            all_products.append(product)

        print(f"Fetched {len(products)} products from page {page}")
        page += 1

    print(f"Total products fetched: {len(all_products)}")
    return all_products
