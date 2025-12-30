import requests
from bs4 import BeautifulSoup
import time
from urllib.parse import urljoin, urlparse

# Configurable delay (seconds) between requests
default_delay = 2

def fetch_page(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as e:
        print(f"[ERROR] Failed to fetch {url}: {e}")
        return None

def extract_links_and_info(html, base_url):
    soup = BeautifulSoup(html, 'html.parser')
    links = set()
    for a in soup.find_all('a', href=True):
        href = urljoin(base_url, str(a['href']))
        if urlparse(href).netloc == urlparse(base_url).netloc:
            links.add(href)
    # Example: extract all text in <p> tags
    info = [p.get_text(strip=True) for p in soup.find_all('p')]
    return links, info

def crawl(url, visited, delay=default_delay, max_depth=2, depth=0):
    if url in visited or depth > max_depth:
        return
    print(f"\n[CRAWL] Visiting: {url}")
    visited.add(url)
    html = fetch_page(url)
    if not html:
        return
    links, info = extract_links_and_info(html, url)
    print(f"[INFO] Found {len(links)} links and {len(info)} info blocks on {url}")
    for i, text in enumerate(info[:5], 1):  # Print up to 5 info blocks
        print(f"  [INFO {i}]: {text}")
    time.sleep(delay)
    for link in links:
        crawl(link, visited, delay, max_depth, depth+1)

def main():
    start_url = input("Enter the starting URL: ").strip()
    delay = input(f"Enter delay between requests in seconds (default {default_delay}): ").strip()
    delay = int(float(delay)) if delay else default_delay
    max_depth = input("Enter crawl depth (default 2): ").strip()
    max_depth = int(max_depth) if max_depth else 2
    visited = set()
    crawl(start_url, visited, delay, max_depth)

if __name__ == "__main__":
    main()
