# Treisis Scrape
![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB)
![Interface](https://img.shields.io/badge/interface-CLI-purple)
![Treisis Scrape CLI](images/preview.png)
Install: `python -m pip install -r requirements.txt`
Run: `python main.py` or `python main.py --help`.
Commands: crawl URL --max-pages 50; extract --url URL --selector h1; extract --file data/pages.json; discover; scrape; watch --interval 60.
Only scrape permitted public pages. Requests does not execute JavaScript. Redirects are skipped. Crawling saves successfully fetched HTML pages, limited by the number of attempted pages. JSON outputs overwrite previous runs. LiveScore selectors are inherited from the previous design and have not been verified live.
