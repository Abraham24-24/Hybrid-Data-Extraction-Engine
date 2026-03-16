\# Hybrid Data Extraction Engine



A modular Python scraping pipeline designed to extract structured datasets from multiple web sources including static HTML pages, asynchronous endpoints, APIs, and JavaScript-rendered content.



This project demonstrates a scalable data extraction architecture similar to those used in real-world data engineering pipelines and AI training data collection systems.



\---



\## System Architecture



The scraping engine is designed using a modular pipeline architecture.



Each data source is handled by an independent scraper module and then aggregated into a unified dataset.



Pipeline components:



1\. Static Scraper  

Handles traditional HTML pages using Requests + BeautifulSoup.



2\. Async Scraper  

Performs concurrent HTTP requests using aiohttp to increase scraping speed.



3\. API Scraper  

Retrieves structured data directly from API endpoints.



4\. Selenium Scraper  

Extracts content from JavaScript-rendered pages.



5\. Request Manager  

Handles retries, headers, and proxy configuration.



6\. Logging System  

Records pipeline execution and failures.



7\. Data Aggregation Layer  

Combines all scraped data and exports structured datasets.





\---



\## Key Features



\- Static HTML scraping using Requests + BeautifulSoup  

\- Asynchronous concurrent scraping using aiohttp  

\- API data extraction  

\- JavaScript-rendered page scraping using Selenium  

\- Centralized request manager with retry logic  

\- Proxy-ready environment configuration  

\- Configurable scraping pipeline  

\- Structured dataset export (CSV and JSON)  

\- Logging system for monitoring pipeline execution  



\---



\## Project Structure



hybrid\_extraction\_engine



scrapers  

\- static\_scraper.py  

\- async\_scraper.py  

\- api\_scraper.py  

\- selenium\_scraper.py  



utils  

\- request\_manager.py  

\- logger.py  



data  

\- .gitkeep  



logs  

\- .gitkeep  



run.py  

config.py  

requirements.txt  

README.md  

.gitignore  



\---



\## Data Pipeline Flow



1\. Static scraper extracts HTML content from paginated pages.  

2\. Async scraper performs concurrent requests to increase scraping speed.  

3\. API scraper retrieves structured data from endpoints.  

4\. Selenium scraper handles JavaScript-rendered pages.  

5\. All extracted datasets are merged into a unified dataset.  

6\. The final dataset is exported as:



data/dataset.csv  

data/dataset.json



\---



\## Installation



Clone the repository:



git clone https://github.com/Pillze24/hybrid\_extraction\_engine.git



Move into the project directory:



cd hybrid\_extraction\_engine



Install dependencies:



pip install -r requirements.txt



\---



\## Running the Pipeline



Execute the scraping engine:



python run.py



After execution the dataset will be saved in:



data/dataset.csv  

data/dataset.json



\---



\## Technologies Used



Python  

Requests  

BeautifulSoup  

aiohttp  

Selenium  

Pandas  

python-dotenv  



\---



\## Use Cases



This project demonstrates architecture used for:



\- Web data extraction  

\- Automated dataset generation  

\- Data collection for AI training pipelines  

\- Large-scale scraping workflows  



\---



\## Disclaimer



This project is built for educational and demonstration purposes only.



Always respect website Terms of Service and robots.txt policies when scraping.

