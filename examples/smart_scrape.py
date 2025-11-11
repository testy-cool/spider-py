"""
Example demonstrating smart scraping with spider-py.

Smart scrape uses AI to extract clean, structured content from web pages,
removing noise like ads, navigation, and other non-essential elements.
"""

import asyncio
from spider_rs import Website


async def basic_smart_scrape():
    """Basic smart scrape example"""
    print("=== Basic Smart Scrape ===")

    website = Website("https://example.com")
    website.scrape_smart()

    pages = website.get_pages()
    for page in pages:
        print(f"\nURL: {page.url}")
        print(f"Status: {page.status_code}")
        print(f"Content preview: {page.content[:300] if page.content else 'No content'}...")


async def smart_scrape_with_callback():
    """Smart scrape with streaming callback"""
    print("\n=== Smart Scrape with Callback ===")

    def on_page(page):
        print(f"\nPage scraped: {page.url}")
        print(f"Status: {page.status_code}")
        if page.content:
            print(f"Content length: {len(page.content)}")
            print(f"Preview: {page.content[:200]}...")

    website = Website("https://example.com")
    website.scrape_smart(on_page_event=on_page)

    print(f"\nTotal pages scraped: {len(website.get_pages())}")


async def smart_scrape_background():
    """Smart scrape running in background"""
    print("\n=== Background Smart Scrape ===")

    def on_page(page):
        print(f"Scraped in background: {page.url}")

    website = Website("https://example.com")
    website.scrape_smart(on_page_event=on_page, background=True)

    print("Smart scrape started in background...")
    print("Waiting for completion...")

    # In a real application, you would do other work here
    await asyncio.sleep(5)

    print(f"Pages scraped: {len(website.get_pages())}")


async def smart_scrape_with_options():
    """Smart scrape with additional configuration"""
    print("\n=== Smart Scrape with Options ===")

    website = (
        Website("https://example.com")
        .with_headers({"User-Agent": "MyBot/1.0"})
        .with_depth(2)
        .with_delay(100)  # 100ms delay between requests
        .with_budget({"*": 10})  # Max 10 pages
    )

    website.scrape_smart()

    pages = website.get_pages()
    print(f"\nScraped {len(pages)} pages with clean content")

    for page in pages:
        print(f"\n{page.url}")
        if page.content:
            print(f"  Content length: {len(page.content)}")


async def compare_scrape_vs_smart_scrape():
    """Compare regular scrape vs smart scrape"""
    print("\n=== Regular Scrape vs Smart Scrape ===")

    url = "https://example.com"

    # Regular scrape
    print("\n1. Regular scrape (raw HTML):")
    website_regular = Website(url)
    website_regular.scrape()
    pages_regular = website_regular.get_pages()

    if pages_regular:
        page = pages_regular[0]
        print(f"Content length: {len(page.content) if page.content else 0}")
        print(f"Preview: {page.content[:200] if page.content else 'No content'}...")

    # Smart scrape
    print("\n2. Smart scrape (clean content):")
    website_smart = Website(url)
    website_smart.scrape_smart()
    pages_smart = website_smart.get_pages()

    if pages_smart:
        page = pages_smart[0]
        print(f"Content length: {len(page.content) if page.content else 0}")
        print(f"Preview: {page.content[:200] if page.content else 'No content'}...")


async def main():
    """Run smart scrape examples"""
    print("Smart Scrape Examples")
    print("=" * 50)

    # Run one example at a time to see the output clearly
    await basic_smart_scrape()

    # Uncomment to try other examples:
    # await smart_scrape_with_callback()
    # await smart_scrape_background()
    # await smart_scrape_with_options()
    # await compare_scrape_vs_smart_scrape()

    print("\n" + "=" * 50)
    print("Smart scrape benefits:")
    print("  - Extracts clean, readable content")
    print("  - Removes ads, navigation, and clutter")
    print("  - AI-powered content extraction")
    print("  - Works with regular scrape() options")


if __name__ == "__main__":
    asyncio.run(main())
