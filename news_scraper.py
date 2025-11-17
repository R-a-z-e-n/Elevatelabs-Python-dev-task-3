import requests
from bs4 import BeautifulSoup
from datetime import datetime

def scrape_bbc_news():
    """
    Scrape top headlines from BBC News website.
    Uses requests to fetch HTML and BeautifulSoup to parse headlines.
    """
    try:
        # Set up headers to mimic a browser request
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        # Fetch the BBC News homepage
        print("Fetching headlines from BBC News...")
        response = requests.get('https://www.bbc.com/news', headers=headers, timeout=10)
        response.raise_for_status()
        
        # Parse the HTML content
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find all headline tags (h2 and h3 tags commonly contain headlines on BBC)
        headlines = []
        
        # Search for h2 and h3 tags that contain headlines
        for tag in soup.find_all(['h2', 'h3']):
            # Get the text content
            text = tag.get_text(strip=True)
            
            # Filter out empty strings and duplicates
            if text and text not in headlines and len(text) > 5:
                headlines.append(text)
        
        # If we found fewer headlines, also search for article links
        if len(headlines) < 10:
            for link in soup.find_all('a', {'data-testid': 'internal-link'}):
                text = link.get_text(strip=True)
                if text and text not in headlines and len(text) > 5:
                    headlines.append(text)
        
        return headlines[:20]  # Return top 20 headlines
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the page: {e}")
        return []

def save_headlines_to_file(headlines, filename='headlines.txt'):
    """
    Save the scraped headlines to a text file.
    """
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write("=" * 60 + "\n")
            file.write("TOP NEWS HEADLINES\n")
            file.write(f"Scraped on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            file.write("=" * 60 + "\n\n")
            
            for idx, headline in enumerate(headlines, 1):
                file.write(f"{idx}. {headline}\n")
                file.write("-" * 60 + "\n")
        
        print(f"✓ Successfully saved {len(headlines)} headlines to '{filename}'")
        return True
    except IOError as e:
        print(f"Error saving file: {e}")
        return False

def main():
    """
    Main function to run the news scraper.
    """
    print("=" * 60)
    print("NEWS HEADLINE SCRAPER")
    print("=" * 60)
    
    # Scrape headlines
    headlines = scrape_bbc_news()
    
    if headlines:
        print(f"\n✓ Scraped {len(headlines)} headlines:\n")
        for idx, headline in enumerate(headlines[:10], 1):
            print(f"{idx}. {headline}")
        
        # Save to file
        save_headlines_to_file(headlines)
        print("\n" + "=" * 60)
    else:
        print("✗ No headlines found. Please check your internet connection.")

if __name__ == '__main__':
    main()
