import argparse
from config import MAX_PAGES, START_URL, POLL_INTERVAL
from crawler import crawl
from scraper import scrape_pages
from storage import save_json, load_urls
from livescore import discover, scrape_matches, watch
from menu import run_menu
from browser_scraper import scrape_browser

def positive(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError('Must be positive')
    return number

def build_parser():
    parser = argparse.ArgumentParser(description='Treisis Scrape')
    commands = parser.add_subparsers(dest='command')
    p = commands.add_parser('crawl', help='Crawl a website')
    p.add_argument('url'); p.add_argument('--max-pages', type=positive, default=MAX_PAGES)
    p.add_argument('--output', default='data/pages.json')
    p = commands.add_parser('extract', help='General website scraper')
    source = p.add_mutually_exclusive_group(required=True)
    source.add_argument('--url'); source.add_argument('--file')
    p.add_argument('--selector'); p.add_argument('--html', action='store_true')
    p.add_argument('--output', default='data/scraped.json')
    p = commands.add_parser('browser', help='Scrape rendered JavaScript pages in a visible browser')
    p.add_argument('--url', required=True)
    p.add_argument('--selector'); p.add_argument('--html', action='store_true')
    p.add_argument('--output', default='data/browser_scraped.json')
    p = commands.add_parser('discover', help='Discover LiveScore football pages')
    p.add_argument('--max-pages', type=positive, default=MAX_PAGES)
    p = commands.add_parser('scrape', help='Scrape LiveScore matches')
    p.add_argument('--url', default=START_URL)
    p = commands.add_parser('watch', help='Monitor LiveScore matches')
    p.add_argument('--url', default=START_URL); p.add_argument('--interval', type=positive, default=POLL_INTERVAL)
    return parser

def main():
    parser = build_parser()
    args = parser.parse_args()
    if args.command is None: run_menu(parser)
    elif args.command == 'crawl': save_json(args.output, crawl(args.url, args.max_pages))
    elif args.command == 'extract': save_json(args.output, scrape_pages([args.url] if args.url else load_urls(args.file), args.selector, args.html))
    elif args.command == 'browser': save_json(args.output, scrape_browser(args.url, args.selector, args.html))
    elif args.command == 'discover': discover(args.max_pages)
    elif args.command == 'scrape': save_json('data/livescore_matches.json', scrape_matches(args.url))
    elif args.command == 'watch': watch(args.url, args.interval)

if __name__ == '__main__':
    main()
