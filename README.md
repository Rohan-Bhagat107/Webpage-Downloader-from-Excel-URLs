# Webpage-Downloader-from-Excel-URLs
A Python script that downloads webpages from URLs listed in Excel files. It processes multiple Excel files, extracts URLs from a specified column, saves the webpages as HTML files, and logs the download status in a CSV. Uses pandas, requests, and BeautifulSoup for data handling and scraping.

Features

Batch processing of multiple Excel files within a folder.

Supports .xlsx and .xls Excel formats.

Validates input/output directories and Excel column presence.

Downloads webpages using requests and parses them with BeautifulSoup for clean HTML formatting.

Saves downloaded pages with sequential filenames (file_1.html, file_2.html, etc.).

Generates a CSV log file detailing success or failure for each URL, along with error messages if any.

Handles network timeouts and HTTP errors gracefully.

Usage

Place your Excel files containing URLs in a folder.

Run the script and provide:

The folder path containing the Excel files.

The column name that contains the URLs.

The output directory to save the downloaded HTML files.

The desired name for the download log CSV file.

The script will process each Excel file, download all valid URLs, save the pages as HTML, and log the results.
