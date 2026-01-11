from scraper.fetcher import fetch_page
from scraper.parser import parse_headlines
from scraper.saver import save_json, save_csv
from scraper.utils import can_scrape, apply_delay
from config import NEWS_URL, DELAY, KEYWORD

def main():
    if not can_scrape(NEWS_URL):
        print("Scraping not allowed by robots.txt")
        return

    html = fetch_page(NEWS_URL)
    apply_delay(DELAY)

    headlines = parse_headlines(html)

    if KEYWORD:
        headlines = [h for h in headlines if KEYWORD.lower() in h["title"].lower()]

    save_json(headlines, "data/headlines.json")
    save_csv(headlines, "data/headlines.csv")

    print(f"Saved {len(headlines)} headlines successfully!")

if __name__ == "__main__":
    main()
