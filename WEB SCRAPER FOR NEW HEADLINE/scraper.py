import requests
from bs4 import BeautifulSoup
import json

def scrape_headlines():
    """
    Scrapes the front-page headlines from Hacker News.
    Uses fallback selectors to ensure robustness against layout changes.
    """
    url = "https://news.ycombinator.com/"
    # Mimic a standard desktop browser User-Agent
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    print(f"Fetching headlines from {url}...")
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error fetching the webpage: {e}")
        return []
    
    soup = BeautifulSoup(response.text, "html.parser")
    headlines = []
    
    # Primary selector: modern Hacker News title line structure (span.titleline > a)
    title_spans = soup.select("span.titleline > a")
    for span in title_spans:
        headlines.append(span.get_text(strip=True))
        
    # First fallback: legacy titlelink or storylink class directly on 'a' tags
    if not headlines:
        title_links = soup.select("a.titlelink") or soup.select("a.storylink")
        for link in title_links:
            headlines.append(link.get_text(strip=True))
            
    # Second fallback: general title cell 'a' tags
    if not headlines:
        td_titles = soup.select("td.title > a")
        for link in td_titles:
            headlines.append(link.get_text(strip=True))
            
    return headlines

def save_headlines(headlines, filename="headlines.txt"):
    """
    Saves the list of headlines to a text file, numbering them sequentially.
    """
    if not headlines:
        print("No headlines found to save.")
        return
        
    print(f"Saving {len(headlines)} headlines to {filename}...")
    try:
        with open(filename, "w", encoding="utf-8") as f:
            for i, headline in enumerate(headlines, 1):
                f.write(f"{i}. {headline}\n")
        print(f"Successfully saved to {filename}")
    except IOError as e:
        print(f"Error saving to file: {e}")

def save_headlines_json(headlines, filename="headlines.json"):
    """
    Saves the list of headlines as a JSON array.
    """
    if not headlines:
        print("No headlines found to save to JSON.")
        return
        
    print(f"Saving {len(headlines)} headlines to {filename}...")
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(headlines, f, indent=4, ensure_ascii=False)
        print(f"Successfully saved to {filename}")
    except IOError as e:
        print(f"Error saving JSON file: {e}")

if __name__ == "__main__":
    headlines = scrape_headlines()
    save_headlines(headlines)
    save_headlines_json(headlines)
