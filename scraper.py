from http_client import get_soup

def scrape_page(url, selector=None, html=False):
    soup = get_soup(url)
    elements = soup.select(selector) if selector else [soup]
    if not html:
        for element in soup.select('script, style, noscript'):
            element.decompose()
    return {'url': url, 'selector': selector, 'content': [str(e) if html else e.get_text(' ', strip=True) for e in elements if e.name]}

def scrape_pages(urls, selector=None, html=False):
    results = []
    for url in urls:
        print(f'Scraping {url}')
        try:
            results.append(scrape_page(url, selector, html))
        except Exception as error:
            results.append({'url': url, 'error': str(error)})
    return results
