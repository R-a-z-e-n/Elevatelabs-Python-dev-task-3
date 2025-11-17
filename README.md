# News Headline Scraper

A Python web scraper that fetches and saves top news headlines from BBC News using `requests` and `BeautifulSoup`.

## 📋 Project Overview

This project demonstrates web scraping fundamentals by extracting current news headlines from BBC News and saving them to a formatted text file.

## 🛠️ Tools & Technologies

- **Python 3.13+**
- **requests**: HTTP library for fetching web pages
- **BeautifulSoup4**: HTML parsing and extraction library
- **Standard Library**: datetime for timestamps

## 📁 Files

- `news_scraper.py` - Main Python script containing the scraper logic
- `headlines.txt` - Output file containing scraped headlines with timestamps
- `README.md` - Project documentation

## ✨ Features

- ✅ Fetches BBC News homepage using `requests` library
- ✅ Parses HTML content with `BeautifulSoup`
- ✅ Extracts headlines from `<h2>` and `<h3>` tags
- ✅ Removes duplicate and empty headlines
- ✅ Saves headlines to a formatted text file
- ✅ Includes error handling for network and file I/O issues
- ✅ Browser-like headers to avoid request blocking
- ✅ Timestamps for tracking when headlines were scraped

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Setup

1. Clone or download this project:
```bash
cd "Elevatelabs Python dev task 3"
```

2. Install required dependencies:
```bash
pip install requests beautifulsoup4
```

## 🎯 Usage

Run the scraper:
```bash
python news_scraper.py
```

### Expected Output

The script will:
1. Fetch the BBC News homepage
2. Extract top 20 headlines
3. Display the first 10 headlines in the console
4. Save all 20 headlines to `headlines.txt`

**Console Output:**
```
============================================================
NEWS HEADLINE SCRAPER
============================================================
Fetching headlines from BBC News...

✓ Scraped 20 headlines:

1. Ex-Bangladesh leader Sheikh Hasina sentenced to death...
2. Moment ex-Bangladesh leader Sheikh Hasina's sentence...
...
✓ Successfully saved 20 headlines to 'headlines.txt'
```

**File Output (`headlines.txt`):**
```
============================================================
TOP NEWS HEADLINES
Scraped on: 2025-11-17 17:48:08
============================================================

1. Ex-Bangladesh leader Sheikh Hasina sentenced to death over brutal protests crackdown
...
```

## 📖 How It Works

### 1. **Fetching HTML**
```python
response = requests.get('https://www.bbc.com/news', headers=headers)
```
Uses `requests` library to fetch the BBC News homepage with a user-agent header.

### 2. **Parsing with BeautifulSoup**
```python
soup = BeautifulSoup(response.content, 'html.parser')
headlines = soup.find_all(['h2', 'h3'])
```
Parses the HTML content and searches for headline tags.

### 3. **Saving Results**
```python
with open('headlines.txt', 'w', encoding='utf-8') as file:
    file.write(f"{idx}. {headline}\n")
```
Writes formatted headlines to a text file with timestamps.

## 🔧 Customization

### Change Target Website
Modify the URL in the `scrape_bbc_news()` function:
```python
response = requests.get('YOUR_URL_HERE', headers=headers)
```

### Adjust Number of Headlines
Change the limit in the return statement:
```python
return headlines[:20]  # Change 20 to desired number
```

### Change Output Filename
Modify the function call:
```python
save_headlines_to_file(headlines, 'your_filename.txt')
```

## ⚠️ Notes

- The scraper includes error handling for network failures
- Headlines are limited to prevent incomplete or short text
- Duplicates are automatically removed
- The script respects reasonable request timeouts (10 seconds)
- Make sure you have internet connectivity when running the scraper

## 🤝 Error Handling

The scraper handles common issues:
- **Network errors**: Catches and reports connection issues
- **File I/O errors**: Handles file writing failures gracefully
- **Timeout errors**: 10-second timeout prevents hanging requests

## 📝 License

This project is provided as-is for educational purposes.

## 👨‍💻 Author

Created as a Python web scraping demonstration project.
