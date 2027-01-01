# Hybrid Data Extraction Engine

[![Python CI](https://github.com/Abraham24-24/Hybrid-Data-Extraction-Engine/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Abraham24-24/Hybrid-Data-Extraction-Engine/actions/workflows/ci.yml)

A modular Python data extraction pipeline that collects, validates, deduplicates and exports structured datasets from static HTML pages, asynchronous HTTP requests, REST APIs and JavaScript-rendered websites.

The project demonstrates practical data engineering workflows for automated data collection, dataset preparation and reproducible data processing.

## Verified Pipeline Results

End-to-end test conducted on December 30, 2026, using Python 3.14.3 on Windows.

| Metric | Result |
|---|---:|
| Static HTML records | 60 |
| Asynchronous records | 100 |
| API records | 10 |
| JavaScript-rendered records | 10 |
| Total raw records | 180 |
| Duplicate records removed | 60 |
| Invalid records | 0 |
| Unique validated records | 120 |
| Execution time | Approximately 15 seconds |

Results depend on network conditions, source availability and configuration.

## Features

- Static HTML extraction using Requests and BeautifulSoup.
- Concurrent asynchronous extraction using aiohttp.
- REST API extraction with response validation.
- JavaScript-rendered page extraction using Selenium.
- Configurable pagination and concurrency.
- HTTP request timeouts and retry handling.
- UTF-8 character encoding support.
- Record validation and price normalization.
- Cross-source deduplication with source attribution.
- CSV, JSON and SQLite exports.
- Transactional SQLite dataset replacement.
- Configurable command-line interface.
- Pipeline execution logging.

## System Architecture

```mermaid
flowchart TD
    A[Command-Line Interface] --> B[Static HTML Scraper]
    A --> C[Async Scraper]
    A --> D[API Scraper]
    A --> E[Selenium Scraper]
    B --> F[Data Aggregation]
    C --> F
    D --> F
    E --> F
    F --> G[Data Validation]
    G --> H[Normalization and Deduplication]
    H --> I[CSV Export]
    H --> J[JSON Export]
    H --> K[SQLite Database]
    A -.-> L[Execution Logging]
    H -.-> L
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core pipeline development |
| Requests | HTTP requests |
| BeautifulSoup | HTML parsing |
| lxml | HTML parsing backend |
| aiohttp | Asynchronous HTTP requests |
| asyncio | Concurrent task execution |
| Selenium | Browser-based extraction |
| Pandas | Structured data processing and CSV export |
| SQLite | Local database storage |
| argparse | Command-line configuration |
| python-dotenv | Environment configuration |
| logging | Pipeline monitoring |

## Installation

### Prerequisites

- Python 3.14 was used for the verified development environment.
- Git.
- Google Chrome for Selenium extraction.
- Internet access to the demonstration data sources.

### Clone the repository

```bash
git clone https://github.com/Abraham24-24/Hybrid-Data-Extraction-Engine.git
cd Hybrid-Data-Extraction-Engine
```

### Create a virtual environment

```bash
python -m venv .venv
```

Windows:

```bat
.venv\Scripts\activate
```

Linux and macOS:

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

Verify the installation:

```bash
python -m pip check
```

## Usage

Run the complete pipeline:

```bash
python run.py
```

Display available command-line options:

```bash
python run.py --help
```

Run with custom settings:

```bash
python run.py --static-pages 3 --async-pages 5 --concurrency 3 --api-limit 10
```

Run without Selenium:

```bash
python run.py --skip-selenium
```

Run an offline validation and export demo (no internet required) using the synthetic fixtures in `examples/offline_records.json`: see [docs/offline-demo.md](docs/offline-demo.md).

### Command-Line Options

| Argument | Description | Default |
|---|---|---:|
| --static-pages | Number of static HTML pages, from 1 to 50 | 3 |
| --async-pages | Number of asynchronous pages, from 1 to 50 | 5 |
| --concurrency | Concurrent async connections, from 1 to 5 | 3 |
| --api-limit | Maximum API records, from 1 to 100 | 10 |
| --skip-selenium | Disable browser-based extraction | False |

## Demonstration Data Sources

The current adapters use publicly available demonstration endpoints:

- Books to Scrape — static and asynchronous extraction.
- JSONPlaceholder — REST API extraction.
- Quotes to Scrape — JavaScript-rendered extraction.

These adapters demonstrate extraction techniques without relying on proprietary business datasets.

## Data Processing

The validation module performs the following operations:

1. Rejects malformed or incomplete records.
2. Normalizes title whitespace.
3. Converts book prices into numeric values.
4. Preserves missing prices for non-book records.
5. Classifies records by data type.
6. Identifies duplicate records.
7. Preserves source attribution across overlapping book records.
8. Produces validation statistics.

Books are currently deduplicated using normalized titles and prices. API posts are identified by their source IDs, while quotes are identified by their text and author.

## Output Schema

| Field | Description |
|---|---|
| title | Normalized record title or quote |
| price | Numeric book price, where applicable |
| currency | Currency code for book prices |
| author | Quote author, where applicable |
| source_id | External API record identifier |
| record_type | book, api_post or quote |
| sources | Extraction methods that collected the record |

## Generated Outputs

After successful execution, the pipeline creates:

```text
data/
├── dataset.csv
├── dataset.json
└── dataset.db

logs/
└── pipeline.log
```

The SQLite database contains a records table holding the latest validated dataset.

Each successful export replaces the previous snapshot.

Generated datasets, logs and environment files are excluded from version control.

## Querying the SQLite Database

Example queries:

```sql
SELECT record_type, COUNT(*) AS total_records
FROM records
GROUP BY record_type;
```

```sql
SELECT title, price, currency
FROM records
WHERE record_type = 'book'
ORDER BY price DESC
LIMIT 10;
```

## Project Structure

```text
Hybrid-Data-Extraction-Engine/
├── scrapers/
│   ├── static_scraper.py
│   ├── async_scraper.py
│   ├── api_scraper.py
│   └── selenium_scraper.py
├── utils/
│   ├── request_manager.py
│   ├── logger.py
│   └── sqlite_store.py
├── config.py
├── validator.py
├── run.py
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

## Use Cases

- Learning data engineering and extraction workflows.
- Automated collection of structured demonstration datasets.
- Preparing datasets for analytics and research.
- Experimenting with asynchronous HTTP requests.
- Prototyping multi-source data pipelines.

## Automated Testing

The project includes 30 automated tests covering data validation, SQLite storage, pipeline integration and HTTP reliability. GitHub Actions verifies the test suite on Windows and Ubuntu using Python 3.14.

Run the tests locally:

```bash
python -m unittest discover -s tests -v
```

## Current Limitations

- The current extraction adapters target demonstration websites rather than arbitrary URLs.
- External website changes may affect extraction results.
- Title-and-price deduplication is demonstration-specific and may need stronger product identifiers.
- Individual page failures can produce partially collected datasets.
- Automated tests use mocked network responses; live website availability is not guaranteed.
- Rate-limit handling is currently local to the static request manager.
- Exports are not atomic across all three formats.
- Production-scale reliability and performance have not been established.

## Roadmap

- [x] Static HTML extraction
- [x] Asynchronous extraction
- [x] REST API extraction
- [x] JavaScript-rendered extraction
- [x] Data validation and normalization
- [x] Source-aware deduplication
- [x] CSV and JSON exports
- [x] SQLite integration
- [x] Command-line interface
- [x] Automated unit and integration tests
- [x] GitHub Actions continuous integration
- [x] Static HTTP request reliability improvements
- [ ] Pipeline-wide rate-limit coordination and failure reporting
- [ ] Python package distribution
- [ ] Versioned releases
- [ ] Additional configurable extraction adapters

## Contributing

Feedback, bug reports and suggestions are welcome through GitHub Issues.

Contributors should describe the problem, proposed improvement and relevant reproduction steps when applicable.

## Responsible Use

Respect website terms of service, robots.txt directives, applicable data protection requirements and reasonable request limits.

The project is intended for educational, research and authorized data extraction workflows.

## License

The original software in this repository is distributed under the MIT License.

Third-party content and extracted data remain subject to their respective terms and rights.

See LICENSE for details.

## Maintainer

Abraham Adeboye

GitHub: https://github.com/Abraham24-24
