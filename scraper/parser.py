from bs4 import BeautifulSoup

def parse_headlines(html):
    soup = BeautifulSoup(html, "html.parser")
    headlines = []

    for item in soup.find_all("a"):
        title = item.get_text(strip=True)
        link = item.get("href")

        if title and link and link.startswith("/"):
            headlines.append({
                "title": title,
                "url": "https://www.bbc.com" + link
            })

    return headlines
