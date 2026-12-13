import time
from urllib.parse import urlsplit
import requests
from bs4 import BeautifulSoup
from config import REQUEST_DELAY, TIMEOUT

session = requests.Session()
session.headers['User-Agent'] = 'TreisisScrape/1.0'
last_request = 0

def request(url):
    global last_request
    time.sleep(max(0, REQUEST_DELAY - (time.monotonic() - last_request)))
    try:
        return session.get(url, timeout=TIMEOUT, allow_redirects=False)
    finally:
        last_request = time.monotonic()

def get_soup(url):
    parts = urlsplit(url)
    if parts.scheme not in ('http', 'https') or not parts.hostname:
        raise ValueError('Enter a valid HTTP or HTTPS URL')
    response = request(url)
    if 300 <= response.status_code < 400:
        raise ValueError('Redirect: use the final URL directly')
    response.raise_for_status()
    if 'html' not in response.headers.get('Content-Type', '').lower():
        raise ValueError('Not an HTML page')
    return BeautifulSoup(response.text, 'html.parser')
