from urllib.parse import urlsplit
from bs4 import BeautifulSoup


def scrape_browser(url, selector=None, html=False):
    from playwright.sync_api import sync_playwright

    if urlsplit(url).scheme not in ('http', 'https') or not urlsplit(url).hostname:
        raise ValueError('Enter a valid HTTP or HTTPS URL')

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        try:
            page = browser.new_page()
            response = page.goto(url, wait_until='domcontentloaded', timeout=60000)
            if response and response.status >= 400:
                raise RuntimeError(f'HTTP {response.status}')
            print('Browser open. Wait for the content, scroll or interact as needed.')
            input('Press Enter here when the page is ready to scrape...')
            soup = BeautifulSoup(page.content(), 'html.parser')
            if not html:
                for element in soup.select('script, style, noscript'):
                    element.decompose()
            elements = soup.select(selector) if selector else [soup]
            content = [str(e) if html else e.get_text(' ', strip=True) for e in elements]
            print(f'Elements found: {len(content)}')
            return {'url': url, 'final_url': page.url, 'selector': selector, 'content': content}
        finally:
            browser.close()
