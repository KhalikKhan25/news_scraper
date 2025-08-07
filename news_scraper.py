import requests
from bs4 import BeautifulSoup
import time
from datetime import datetime

def scrape_news_headlines(url, output_file="headlines.txt"):
    """
    Scrape news headlines from a given URL and save to a text file
    
    Args:
        url (str): The URL to scrape headlines from
        output_file (str): Name of the output text file
    
    Returns:
        list: List of scraped headlines
    """
    
    # Headers to mimic a real browser request
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    headlines = []
    
    try:
        print(f"Fetching content from: {url}")
        
        # Make GET request to the website
        response = requests.get(url, headers=headers)
        
        # Check if request was successful
        if response.status_code == 200:
            print(f"✅ Successfully fetched content (Status: {response.status_code})")
            
            # Parse HTML content with BeautifulSoup
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find headlines - trying multiple selectors for different news sites
            headline_selectors = [
                'h2',           # Most common headline tag
                'h1',           # Alternative headline tag
                'h3',           # Smaller headlines
                '.headline',    # Common class name
                '.title',       # Alternative class name
                '[class*="headline"]',  # Any class containing "headline"
                '[class*="title"]'      # Any class containing "title"
            ]
            
            print("Searching for headlines...")
            
            for selector in headline_selectors:
                found_headlines = soup.find_all(selector)
                if found_headlines:
                    print(f"Found {len(found_headlines)} headlines using selector: {selector}")
                    
                    for headline in found_headlines:
                        # Extract text and clean it
                        headline_text = headline.get_text().strip()
                        
                        # Skip empty headlines or very short ones
                        if headline_text and len(headline_text) > 10:
                            headlines.append(headline_text)
                    
                    # If we found headlines, break to avoid duplicates
                    if headlines:
                        break
            
            # Remove duplicates while preserving order
            unique_headlines = []
            seen = set()
            for headline in headlines:
                if headline not in seen:
                    unique_headlines.append(headline)
                    seen.add(headline)
            
            headlines = unique_headlines
            
            if headlines:
                print(f"📰 Successfully scraped {len(headlines)} unique headlines")
                
                # Save headlines to file
                save_headlines_to_file(headlines, output_file, url)
                
            else:
                print("❌ No headlines found. The website structure might be different.")
                print("Try inspecting the HTML structure of the target website.")
                
        else:
            print(f"❌ Failed to fetch content. Status code: {response.status_code}")
            
    except requests.RequestException as e:
        print(f"❌ Request error: {e}")
    except Exception as e:
        print(f"❌ An error occurred: {e}")
    
    return headlines

def save_headlines_to_file(headlines, filename, source_url):
    """
    Save headlines to a text file with timestamp and source
    
    Args:
        headlines (list): List of headlines to save
        filename (str): Output filename
        source_url (str): Source URL for reference
    """
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            # Write header with metadata
            file.write(f"News Headlines Scraped on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            file.write(f"Source: {source_url}\n")
            file.write(f"Total Headlines: {len(headlines)}\n")
            file.write("=" * 80 + "\n\n")
            
            # Write headlines
            for i, headline in enumerate(headlines, 1):
                file.write(f"{i}. {headline}\n")
        
        print(f"💾 Headlines saved to '{filename}'")
        
    except Exception as e:
        print(f"❌ Error saving to file: {e}")

def main():
    """
    Main function to run the news scraper
    """
    print("🕷️  News Headlines Web Scraper")
    print("=" * 50)
    
    # List of popular news websites to try (free and accessible)
    news_sites = {
        "BBC News": "https://www.bbc.com/news",
        "Reuters": "https://www.reuters.com",
        "The Guardian": "https://www.theguardian.com",
        "CNN": "https://www.cnn.com",
        "NPR": "https://www.npr.org"
    }
    
    print("Available news sources:")
    for i, (name, url) in enumerate(news_sites.items(), 1):
        print(f"{i}. {name}")
    
    print("\nNote: Some sites may have anti-scraping measures.")
    print("For demonstration, we'll try BBC News first.\n")
    
    # Default to BBC News (usually scraper-friendly)
    target_url = news_sites["BBC News"]
    output_filename = "bbc_headlines.txt"
    
    # Scrape headlines
    scraped_headlines = scrape_news_headlines(target_url, output_filename)
    
    if scraped_headlines:
        print(f"\n📋 Preview of scraped headlines:")
        print("-" * 50)
        for i, headline in enumerate(scraped_headlines[:5], 1):  # Show first 5
            print(f"{i}. {headline}")
        
        if len(scraped_headlines) > 5:
            print(f"... and {len(scraped_headlines) - 5} more headlines")
    
    print("\n✨ Scraping completed!")

# Alternative function for custom URL scraping
def scrape_custom_url():
    """
    Function to scrape headlines from a custom URL
    """
    print("🔧 Custom URL Scraper")
    print("-" * 30)
    
    url = input("Enter the news website URL: ").strip()
    if not url:
        print("❌ No URL provided")
        return
    
    filename = input("Enter output filename (default: headlines.txt): ").strip()
    if not filename:
        filename = "headlines.txt"
    
    scrape_news_headlines(url, filename)

if __name__ == "__main__":
    # You can uncomment the line below to use custom URL input instead
    # scrape_custom_url()
    
    main()