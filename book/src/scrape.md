# Scrape

Scape a website and collect the resource data.

```py
import asyncio
from spider_rs import Website

async def main():
    website = Website("https://choosealicense.com")
    website.scrape()
    print(website.get_pages())
    # [ { url: "https://rsseau.fr/blog", html: "<html>...</html>"}, ...]

asyncio.run(main())
```

## Headless Chrome

Headless Chrome rendering can be done by setting the third param in `crawl` or `scrape` to `true`.
It will attempt to connect to chrome running remotely if the `CHROME_URL` env variable is set with chrome launching as a fallback. Using a remote connection with `CHROME_URL` will
drastically speed up runs.

```py
import asyncio
from spider_rs import Website

async def main():
    website = Website("https://choosealicense.com")
    website.scrape(NULL, NULL, True)
    print(website.get_pages())
    # [ { url: "https://rsseau.fr/blog", html: "<html>...</html>"}, ...]

asyncio.run(main())
```

## Smart Scrape

Smart scrape uses AI to extract clean, structured content from web pages, automatically removing ads, navigation, and other non-essential elements.

```py
import asyncio
from spider_rs import Website

async def main():
    website = Website("https://choosealicense.com")
    website.scrape_smart()

    # Get pages with clean, AI-extracted content
    pages = website.get_pages()
    for page in pages:
        print(f"URL: {page.url}")
        print(f"Clean content: {page.content}")

asyncio.run(main())
```

### Smart Scrape with Callback

Stream pages as they're scraped:

```py
import asyncio
from spider_rs import Website

async def main():
    def on_page(page):
        print(f"Scraped: {page.url}")
        print(f"Content: {page.content[:200]}...")

    website = Website("https://choosealicense.com")
    website.scrape_smart(on_page_event=on_page)

asyncio.run(main())
```

### Background Smart Scrape

Run smart scrape in the background:

```py
import asyncio
from spider_rs import Website

async def main():
    def on_page(page):
        print(f"Scraped: {page.url}")

    website = Website("https://choosealicense.com")
    website.scrape_smart(on_page_event=on_page, background=True)

    # Do other work while scraping continues...
    await asyncio.sleep(5)

    print(f"Scraped {len(website.get_pages())} pages")

asyncio.run(main())
```

Smart scrape benefits:
- AI-powered content extraction
- Removes ads, navigation, and clutter
- Returns clean, readable content
- Works with all Website configuration options (proxies, headers, etc.)
- Supports streaming callbacks and background execution
