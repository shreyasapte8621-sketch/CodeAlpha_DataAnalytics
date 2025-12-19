# Task 1 – Web Scraping (Highest-Grossing Movies)

## Overview
This task focuses on data collection. The objective is to scrape reliable movie revenue data from Wikipedia and store it in a clean, structured CSV file for further analysis.

The scraper uses Requests to avoid HTTP 403 errors and pandas.read_html to robustly parse Wikipedia tables.

## Data Source
Wikipedia – List of highest-grossing films

## What This Script Does
1. Sends an HTTP request with a browser-like User-Agent
2. Downloads the HTML content of the page
3. Extracts the main table containing movie data
4. Renames and maps columns correctly
5. Cleans:
   - Release Year (extracts valid 4-digit year)
   - Worldwide Gross (removes currency symbols and commas)
6. Saves the cleaned data to a CSV file

## Output
File: top_movies_all_time_final.csv

## How to Run
cd "D:\Projects\CodeAlpha_DataAnalytics\Task 1 Web Scraping"
python scraper.py


## Learning Outcomes
- Handling real-world web data
- Avoiding bot blocking using headers
- Parsing HTML tables reliably
- Data cleaning at the source level
