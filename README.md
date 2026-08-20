# You can test the project on this website 
link - https://hiring.tealindia.in/assessments/data-engineer-task-1/search.html

## before running the scraper.py file make sure to run this code 
 $env:PORTAL_ACCESS_TOKEN="YOUR_TOKEN"
 and the token is present inside network -> ticker -> Cookies


# Public Tender Data Scraper

A Python-based data scraper developed for a Data Engineering assessment. The scraper interacts with a web application's backend API, handles authenticated sessions, paginated results, transient server failures, and exports the collected tender data into a CSV file.

## Features

- Authenticated API session handling
- Uses environment variables for access credentials
- CAPTCHA input through the terminal
- Searches tender records using digits `0-9`
- Automatic pagination
- Handles transient `502`, `503`, and `504` errors
- Exponential backoff retry mechanism
- Collects all available tender records
- Removes no data unnecessarily and preserves the source values
- Exports results to UTF-8 CSV
- Verified 300 unique tender records

## Tech Stack

- Python 3
- Requests
- BeautifulSoup4
- CSV module
- REST API
- HTTP Sessions

## Project Structure

```text
data-engineer/
│
├── scraper.py
├── tenders_raw.csv
├── requirements.txt
├── README.md
├── .gitignore
└── myvenv/              # Local virtual environment - not committed
