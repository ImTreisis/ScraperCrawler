from collections import deque
from urllib.parse import urljoin, urlsplit, urldefrag
from http_client import get_soup
from config import MAX_PAGES

def find_links(soup, url):
    links = []
    for anchor in soup.select('a[href]'):
        link = urldefrag(urljoin(url, anchor['href']))[0]
        if urlsplit(link).scheme in ('http', 'https'):
            links.append(link)
    return links

def crawl(start_url, max_pages=MAX_PAGES, prefix=None):
    start_url = urldefrag(start_url)[0]
    queue = deque([start_url])
    seen = {start_url}
    pages = []
    attempts = 0
    while queue and attempts < max_pages:
        url = queue.popleft()
        attempts += 1
        print(f'[{attempts}/{max_pages}] {url}')
        try:
            soup = get_soup(url)
        except Exception as error:
            print(f'Skipped: {error}')
            continue
        pages.append(url)
        for link in find_links(soup, url):
            if urlsplit(link).netloc != urlsplit(start_url).netloc:
                continue
            if prefix and not urlsplit(link).path.startswith(prefix):
                continue
            if link not in seen:
                seen.add(link)
                queue.append(link)
    return pages
