"""
Example demonstrating proxy authentication with spider-py.

This example shows different ways to configure authenticated proxies:
1. Standard URL format: "http://user:pass@host:port"
2. Colon-separated format: "host:port:user:pass"
3. Multiple proxies with different protocols (HTTP, SOCKS5)
"""

import asyncio
from spider_rs import Website


async def example_colon_separated_format():
    """Example using host:port:user:pass format (most compact)"""
    print("=== Example 1: Colon-separated format ===")

    # Format: host:port:username:password
    website = Website("https://httpbin.org/ip").with_proxies(
        ["proxy.example.com:8080:myuser:mypassword"],
        protocol="http"  # Optional: defaults to "http" if not specified
    )

    website.scrape()
    pages = website.get_pages()

    for page in pages:
        print(f"URL: {page.url}")
        print(f"Status: {page.status_code}")
        print(f"Content preview: {page.content[:200] if page.content else 'No content'}")


async def example_standard_url_format():
    """Example using standard URL format with embedded credentials"""
    print("\n=== Example 2: Standard URL format ===")

    # Standard format with protocol included
    website = Website("https://httpbin.org/ip").with_proxies([
        "http://myuser:mypassword@proxy.example.com:8080"
    ])

    website.scrape()
    pages = website.get_pages()

    for page in pages:
        print(f"URL: {page.url}")
        print(f"Status: {page.status_code}")


async def example_socks5_proxy():
    """Example using SOCKS5 proxy with authentication"""
    print("\n=== Example 3: SOCKS5 proxy ===")

    # SOCKS5 proxy with authentication
    website = Website("https://httpbin.org/ip").with_proxies(
        ["proxy.example.com:1080:myuser:mypassword"],
        protocol="socks5"  # Use SOCKS5 protocol
    )

    website.scrape()
    pages = website.get_pages()

    for page in pages:
        print(f"URL: {page.url}")
        print(f"Status: {page.status_code}")


async def example_multiple_proxies():
    """Example with multiple proxies (for rotation/failover)"""
    print("\n=== Example 4: Multiple proxies ===")

    # Multiple proxies - spider will use them for requests
    website = Website("https://httpbin.org/ip").with_proxies([
        "proxy1.example.com:8080:user1:pass1",
        "proxy2.example.com:8080:user2:pass2",
        "http://user3:pass3@proxy3.example.com:8080",  # Can mix formats
    ])

    website.scrape()
    pages = website.get_pages()

    for page in pages:
        print(f"URL: {page.url}")
        print(f"Status: {page.status_code}")


async def example_smart_crawl_with_proxy():
    """Example using smart crawl with authenticated proxy"""
    print("\n=== Example 5: Smart crawl with proxy ===")

    # Smart crawl uses AI to extract clean content
    website = Website("https://example.com").with_proxies(
        ["proxy.example.com:8080:myuser:mypassword"]
    )

    def on_page(page):
        print(f"Crawled: {page.url}")

    website.crawl_smart(on_page_event=on_page)
    print(f"Total pages crawled: {len(website.get_links())}")


async def example_smart_scrape_with_proxy():
    """Example using smart scrape with authenticated proxy"""
    print("\n=== Example 6: Smart scrape with proxy ===")

    # Smart scrape extracts clean content using AI
    website = Website("https://example.com").with_proxies(
        ["proxy.example.com:8080:myuser:mypassword"]
    )

    website.scrape_smart()
    pages = website.get_pages()

    for page in pages:
        print(f"URL: {page.url}")
        print(f"Content length: {len(page.content) if page.content else 0}")


async def main():
    """
    Run examples (commented out to avoid actual proxy usage).

    To use these examples:
    1. Replace proxy hostnames, ports, usernames, and passwords with your actual proxy credentials
    2. Uncomment the example you want to run
    """

    print("Proxy authentication examples")
    print("=" * 50)
    print("\nNote: Examples are commented out to avoid using invalid proxies.")
    print("Replace proxy credentials with your actual values and uncomment to test.\n")

    # Uncomment the example you want to try:
    # await example_colon_separated_format()
    # await example_standard_url_format()
    # await example_socks5_proxy()
    # await example_multiple_proxies()
    # await example_smart_crawl_with_proxy()
    # await example_smart_scrape_with_proxy()

    print("\nSupported proxy formats:")
    print("  1. host:port:user:pass (converted to http://user:pass@host:port)")
    print("  2. http://user:pass@host:port")
    print("  3. socks5://user:pass@host:port")
    print("  4. host:port (no authentication)")


if __name__ == "__main__":
    asyncio.run(main())
