import time
from config import START_URL, MAX_PAGES, POLL_INTERVAL
from crawler import crawl
from http_client import get_soup
from storage import save_json

def get_text(match, suffix):
    element = match.select_one(f'[data-id$="{suffix}"]')
    return element.get_text(strip=True) if element else None

def scrape_matches(url=START_URL):
    soup = get_soup(url)
    matches = []
    for match in soup.select('[data-id$="_mtc-r"]'):
        matches.append({'id': match.get('data-id'), 'home': get_text(match, '_hm-tm-nm'), 'away': get_text(match, '_aw-tm-nm'), 'home_score': get_text(match, '_hm-sc'), 'away_score': get_text(match, '_aw-sc'), 'status': get_text(match, '_st-tm')})
    if not matches:
        print('No matches found. The page may require JavaScript or selectors may have changed.')
    return matches

def discover(max_pages=MAX_PAGES):
    pages = crawl(START_URL, max_pages, '/en/football/')
    save_json('data/livescore_pages.json', pages)
    return pages

def watch(url=START_URL, interval=POLL_INTERVAL):
    try:
        while True:
            save_json('data/livescore_matches.json', scrape_matches(url))
            time.sleep(max(3, interval))
    except KeyboardInterrupt:
        print('\nMonitoring stopped.')
