from Scraper.shopify_scraper import scrape_shopify_products

def main():
    shop_url = input("Enter Shopify store URL: ").strip() # Strip just to make sure
    # print(shop_url)
    products = scrape_shopify_products(shop_url)

    if products:
        print("\n Sample products:")
        for p in products[:5]:
            print(f"- {p['title']} | {p['price']} | {p['url']}")
    else:
        print("No products found or site not accessible.")

if __name__ == "__main__":
    main()
