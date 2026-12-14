import os
import shutil
from config import MAX_PAGES, START_URL, POLL_INTERVAL
from crawler import crawl
from scraper import scrape_pages
from browser_scraper import scrape_browser
from storage import save_json, load_urls
from livescore import discover, scrape_matches, watch

PURPLE = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"
RESET = "\033[0m"

SPIDER = r'''
⠀⠀⠀⠀⠀⠀⠈⠓⠶⣤⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⢿⣶⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⢠⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢿⣿⣤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⢸⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢿⣿⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⣼⣇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢻⣿⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⣿⣿⠀⠀⠀⠀⠀⣤⣤⣶⣶⣶⣦⡄⠀⠀⢸⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⢻⣿⡀⠀⠀⢠⣾⣿⣿⣻⣿⣿⣿⣿⣷⡀⢸⣿⠇⠀⠀⠀⣰⣦⠀⠀⠀⠀⠀⠀
⠈⢿⣇⠀⠀⣿⣿⣿⣯⣿⣿⣿⣿⣿⣿⣷⣼⣿⠁⠀⠀⣸⣿⠏⠀⠀⠀⠀⠀⠀
⠀⠸⣿⡄⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⢠⣿⠏⠀⠀⠀⠀⠀⠀⠀
⠀⠀⢿⣿⣤⡘⣿⣿⣿⣿⣿⣿⣿⣿⢿⣿⣿⡿⠀⣰⣿⠏⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠈⠙⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣇⣴⡿⠟⠀⠀⣠⣤⣄⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠈⠙⠻⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⠿⠿⡿⠟⠋⠻⣿⣦⡀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣶⣦⣽⣿⣿⣿⣿⣿⡿⠻⣷⣄⠀⠀⠀⠀⠈⠻⣿⣦
⠀⠀⠀⠀⠀⠀⠀⠀⣾⠟⠁⠈⠉⣸⣿⣿⣿⣿⣷⠀⠘⢿⣷⣄⠀⠀⠀⢀⣿⠟
⠀⠀⠀⠀⠀⠀⠀⢸⠃⠀⠀⠀⣰⡿⣻⡏⠙⠳⠃⠀⠀⠀⠙⢿⣿⣦⡴⠟⠁⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣼⡟⢡⣿⠇⠀⠀⠀⠀⠀⠀⠀⠀⠘⢿⣿⡄⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⣴⣿⠋⠀⣼⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣿⣧⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢠⣿⡇⠀⢸⣿⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⣿⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⡆⠀⠀⣿⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⡇⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣸⣿⠀⠀⠀⣿⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣷⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠘⣿⡀⠀⠀⠻⢿⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢧⠀⠀⠀⠈⠻⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⠀⠀⠀⠀⠈⢷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
'''

TITLE = r'''
 _____ ____  _____ ___ ____ ___ ____
|_   _|  _ \| ____|_ _/ ___|_ _/ ___|
  | | | |_) |  _|  | |\___ \| |\___ \
  | | |  _ <| |___ | | ___) | | ___) |
  |_| |_| \_\_____|___|____/___|____/

 ____   ____ ____      _    ____  _____
/ ___| / ___|  _ \    / \  |  _ \| ____|
\___ \| |   | |_) |  / _ \ | |_) |  _|
 ___) | |___|  _ <  / ___ \|  __/| |___
|____/ \____|_| \_\/_/   \_\_|   |_____|
'''


def show_banner():
    options = [('1', 'Crawl a website'), ('2', 'Scrape a website'),
               ('3', 'LiveScore scraper'), ('4', 'Help & commands'),
               ('5', 'Scrape rendered page (Playwright)'), ('0', 'Exit')]
    left = [(line, CYAN) for line in TITLE.strip('\n').splitlines()]
    left += [('', RESET), ('  // CRAWL / DISCOVER / EXTRACT //', PURPLE),
             ('=' * 44, PURPLE)]
    left += [(f'  [{number}] {label}', CYAN) for number, label in options]
    left += [('=' * 44, PURPLE)]

    spider = SPIDER.strip('\n').splitlines()
    width = max(len(line) for line, _ in left)
    gap = 6
    columns, rows = shutil.get_terminal_size((80, 25))
    show_spider = columns >= width + gap + max(map(len, spider)) + 1 and rows >= len(spider) + 2

    if not show_spider:
        for line, colour in left:
            print(colour + line + RESET)
        return

    for i in range(max(len(left), len(spider))):
        line, colour = left[i] if i < len(left) else ('', RESET)
        art = spider[i] if i < len(spider) else ''
        print(colour + line.ljust(width) + RESET + ' ' * gap + PURPLE + art + RESET)


def positive(prompt, default):
    value = int(input(prompt).strip() or default)
    if value < 1:
        raise ValueError('Enter a positive number')
    return value

def again():
    while True:
        choice = input(CYAN + '\n[1] Another website/action  [2] Back  [0] Exit: ' + RESET).strip()
        if choice == '0':
            raise SystemExit(0)
        if choice in ('1', '2'):
            return choice == '1'

def crawl_menu():
    while True:
        url = input('Website URL: ').strip()
        limit = positive('Maximum pages [50]: ', MAX_PAGES)
        save_json('data/pages.json', crawl(url, limit))
        if not again():
            return

def scrape_menu():
    while True:
        choice = input(CYAN + '[1] Enter URL  [2] Load crawled pages  [0] Back: ' + RESET).strip()
        if choice == '0':
            return
        if choice == '1':
            urls = [input('URL: ').strip()]
        elif choice == '2':
            urls = load_urls(input('JSON file [data/pages.json]: ').strip() or 'data/pages.json')
        else:
            continue
        selector = input('CSS selector (blank = entire page): ').strip() or None
        html = input('Save HTML instead of text? [y/N]: ').lower() == 'y'
        save_json('data/scraped.json', scrape_pages(urls, selector, html))
        if not again():
            return

def browser_menu():
    while True:
        url = input('URL (blank = back): ').strip()
        if not url:
            return
        selector = input('CSS selector (blank = entire page): ').strip() or None
        html = input('Save HTML instead of text? [y/N]: ').strip().lower() == 'y'
        save_json('data/browser_scraped.json', scrape_browser(url, selector, html))
        if not again():
            return


def livescore_menu():
    while True:
        choice = input(CYAN + '\n[1] Discover football pages  [2] Scrape matches  [3] Watch  [0] Back: ' + RESET).strip()
        if choice == '0':
            return
        if choice == '1':
            discover(positive('Maximum pages [50]: ', MAX_PAGES))
        elif choice == '2':
            save_json('data/livescore_matches.json', scrape_matches(input('URL [default]: ').strip() or START_URL))
        elif choice == '3':
            watch(input('URL [default]: ').strip() or START_URL, positive('Interval [60]: ', POLL_INTERVAL))
        else:
            continue
        if not again():
            return

def run_menu(parser):
    if os.name == "nt":
        os.system("")  # Enable ANSI colours in modern Windows consoles
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        show_banner()
        choice = input(CYAN + 'SELECT MODULE > ' + RESET).strip()
        try:
            if choice == '1': crawl_menu()
            elif choice == '2': scrape_menu()
            elif choice == '3': livescore_menu()
            elif choice == '5': browser_menu()
            elif choice == '4':
                parser.print_help()
                print('Selectors: #id, .class, h1, div.article, [data-id]')
                print('Use python main.py COMMAND --help for command arguments.')
                input('Press Enter to return...')
            elif choice == '0': return
        except (Exception, KeyboardInterrupt) as error:
            print(f'Action stopped: {error}')
            input('Press Enter to return...')
