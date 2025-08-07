# News Headlines Web Scraper

A Python web scraper that extracts news headlines from popular news websites and saves them to a text file.

## 📋 Project Overview

This project is part of Task 3 for Python Developer Internship. It demonstrates web scraping techniques using Python's `requests` and `BeautifulSoup` libraries to automate data collection from public websites.

## 🛠️ Technologies Used

- **Python 3.x**
- **requests** - For making HTTP requests
- **BeautifulSoup4** - For HTML parsing
- **datetime** - For timestamps

## 📦 Installation

1. Clone this repository:
```bash
git clone https://github.com/KhalikKhan25/news_scraper
cd news_scraper
```

2. Install required packages:
```bash
pip install requests beautifulsoup4
```

Or install from requirements.txt:
```bash
pip install -r requirements.txt
```

## 🚀 Usage

### Basic Usage
Run the main script:
```bash
python news_scraper.py
```

### Custom URL Scraping
To scrape from a custom URL, modify the `main()` function or use the `scrape_custom_url()` function.

### Example Output
The scraper will create a text file (e.g., `bbc_headlines.txt`) containing:
```
News Headlines Scraped on 2024-08-07 14:30:25
Source: https://www.bbc.com/news
Total Headlines: 25
================================================================================

1. Breaking: Major economic summit begins in Geneva
2. Climate change report shows alarming trends
3. Technology sector sees unprecedented growth
...
```

## 🎯 Features

- ✅ **Multiple Selector Strategy**: Tries various CSS selectors to find headlines
- ✅ **Error Handling**: Comprehensive try-except blocks for robust operation
- ✅ **User-Agent Header**: Mimics browser requests to avoid blocking
- ✅ **Duplicate Removal**: Filters out duplicate headlines
- ✅ **Timestamped Output**: Includes scraping date and source information
- ✅ **Clean Text Processing**: Strips whitespace and filters short content

## 📁 Project Structure

```
news-headlines-scraper/
│
├── news_scraper.py          # Main scraper script
├── requirements.txt         # Python dependencies
├── README.md               # Project documentation
├── headlines.txt           # Sample output (generated after running)
└── screenshots/            # Screenshots of output (optional)
```

## 🔍 How It Works

1. **HTTP Request**: Uses `requests.get()` to fetch webpage content
2. **HTML Parsing**: Employs BeautifulSoup to parse HTML structure
3. **Element Selection**: Searches for headline elements using multiple CSS selectors
4. **Text Extraction**: Extracts clean text from HTML elements
5. **Data Processing**: Removes duplicates and filters content
6. **File Output**: Saves results to timestamped text file

## 🌐 Supported News Sites

The scraper is tested with:
- BBC News
- Reuters
- The Guardian
- CNN
- NPR

*Note: Some websites may have anti-scraping measures. Always respect robots.txt and terms of service.*

## 📊 Sample Output

```
🕷️  News Headlines Web Scraper
==================================================
Available news sources:
1. BBC News
2. Reuters
3. The Guardian
4. CNN
5. NPR

Fetching content from: https://www.bbc.com/news
✅ Successfully fetched content (Status: 200)
Searching for headlines...
Found 30 headlines using selector: h2
📰 Successfully scraped 25 unique headlines
💾 Headlines saved to 'bbc_headlines.txt'

📋 Preview of scraped headlines:
--------------------------------------------------
1. Cost of living crisis hits global markets
2. New renewable energy breakthrough announced
3. International trade agreements under review
4. Healthcare system reforms gain momentum
5. Space exploration mission launches successfully
... and 20 more headlines

✨ Scraping completed!
```

## 🚨 Important Notes

### Ethical Considerations
- Always check a website's `robots.txt` file
- Respect rate limits and don't overload servers
- Follow the website's terms of service
- Consider using official APIs when available

### Technical Limitations
- Some websites use JavaScript rendering (requires Selenium)
- Dynamic content may not be captured
- Anti-bot measures may block requests
- Website structure changes can break selectors

## 🔧 Troubleshooting

### Common Issues

**No headlines found:**
- Website structure might have changed
- Try inspecting HTML with browser dev tools
- Modify CSS selectors in the code

**403/429 Status Codes:**
- Website is blocking requests
- Try different User-Agent strings
- Add delays between requests
- Use proxy servers

**Import Errors:**
```bash
pip install --upgrade requests beautifulsoup4
```

## 📚 Learning Resources

### Interview Questions Covered

1. **What is a GET request?**
   - HTTP method to retrieve data from a server
   - Used in `requests.get(url)` to fetch webpage content

2. **How do you install external packages in Python?**
   - Using pip: `pip install package_name`
   - From requirements.txt: `pip install -r requirements.txt`

3. **What is a User-Agent in HTTP?**
   - Header that identifies the client making the request
   - Helps websites understand what browser/application is accessing them

4. **What is soup.find_all() used for?**
   - BeautifulSoup method to find all elements matching a selector
   - Returns a list of matching HTML elements

5. **What are the risks of web scraping?**
   - Legal issues (copyright, terms of service violations)
   - Technical issues (IP blocking, rate limiting)
   - Ethical concerns (server overload, data privacy)

6. **What's the difference between id and class in HTML?**
   - `id`: Unique identifier for a single element
   - `class`: Reusable identifier that can be applied to multiple elements

7. **What is an HTML tag?**
   - Markup elements that define structure and content (e.g., `<h1>`, `<p>`, `<div>`)

8. **What does .text return in BeautifulSoup?**
   - Returns the text content of an element, stripped of HTML tags

9. **What is a try-except block?**
   - Python's error handling mechanism to catch and handle exceptions gracefully

10. **What are HTTP status codes?**
    - Numerical codes indicating the result of HTTP requests
    - 200: Success, 404: Not Found, 403: Forbidden, etc.

## 🤝 Contributing

Feel free to fork this repository and submit pull requests for improvements!

## 📄 License

This project is for educational purposes. Please respect website terms of service and robots.txt when scraping.

---

**Author**: [Khalik Khan]  
**Date**: August 2024  
**Purpose**: Python Developer Internship - Task 3
