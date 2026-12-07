# CodeAlpha — E-Commerce Product Analysis & Insights

**Internship tasks covered:** Web Scraping, Exploratory Data Analysis (EDA), and Data Visualization.

## Project overview
This project collects product-listing information from [Books to Scrape](https://books.toscrape.com/), a public demo website intended for practising web scraping. It cleans the catalogue, calculates descriptive statistics, identifies basic patterns, and creates five charts.

**Important scope note:** The source is a demo bookstore catalogue. It does not provide transaction records, customer demographics, revenue, conversion rates, or actual sales. Therefore, this project analyses listed products, prices, ratings, and availability—not sales performance or customer behaviour.

## Technology
- Python
- Requests and BeautifulSoup
- Pandas and NumPy
- Matplotlib and Seaborn
- VS Code

## Repository structure
```text
CodeAlpha_Ecommerce_Analytics/
├── data/
│   ├── raw/                 # Scraped source CSV
│   └── processed/           # Cleaned data and rating counts
├── outputs/
│   ├── charts/              # Generated PNG charts
│   └── reports/             # Summary, insights, top-price lists
├── src/
│   ├── scraper.py
│   ├── analysis.py
│   └── visualizations.py
├── notebooks/
│   └── Ecommerce_Analytics.ipynb
├── run_project.py
├── requirements.txt
└── README.md
```

## Run in VS Code (Windows)

### 1. Open the project
Extract the ZIP, open VS Code, and choose **File → Open Folder**. Select `CodeAlpha_Ecommerce_Analytics`.

### 2. Create a virtual environment
Open the VS Code terminal (PowerShell):

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this in the current terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Install packages
```powershell
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
```

### 4. Run the complete project
```powershell
py run_project.py
```
This scrapes all catalogue pages, cleans the data, performs EDA, and generates charts.

For a quick connectivity test first:
```powershell
py run_project.py --max-pages 2
```

### 5. View outputs
- `data/raw/ecommerce_products.csv` — raw scraped products
- `data/processed/cleaned_products.csv` — cleaned dataset
- `outputs/reports/summary.json` — numerical summary
- `outputs/reports/key_insights.txt` — written findings
- `outputs/charts/` — five visualizations

## Run individual tasks
```powershell
py -m src.scraper
py -m src.analysis
py -m src.visualizations
```
Run the scraper before the analysis, and analysis before visualizations.

## Research questions
1. What is the distribution and range of listed product prices?
2. Which star rating appears most frequently?
3. What proportion of listed products are marked in stock?
4. Which ten products have the highest listed prices?
5. How do listed prices vary across rating groups?

## Methodology
1. Send HTTP GET requests to the public catalogue with a descriptive user agent.
2. Parse product cards with BeautifulSoup and follow pagination.
3. Extract product title, listed price, star rating, availability, URL, and source page.
4. Remove duplicate URLs, convert price and rating to numeric types, and derive availability status.
5. Calculate descriptive statistics and create visualizations.

## Responsible scraping
- Use this project for educational purposes on the site's demo catalogue.
- Keep the default delay between pages; avoid aggressive request rates.
- Do not bypass access controls, CAPTCHAs, or site restrictions.
- Check the site's current terms and policies before repeated or commercial use.

## Limitations
- The catalogue is a demo dataset and may change over time.
- Listed prices and displayed ratings are not verified sales or review transactions.
- No causal conclusions can be drawn from these descriptive summaries.
- Network access is required to run the scraper.

## Internship submission checklist
- [ ] Run the pipeline successfully.
- [ ] Inspect the CSV and all five charts.
- [ ] Read and personalize `outputs/reports/key_insights.txt`.
- [ ] Add screenshots of your run and charts to your project presentation/video.
- [ ] Push the complete project to a GitHub repository named `CodeAlpha_Ecommerce_Analytics`.
- [ ] Post a video explanation with the repository link on LinkedIn, tagging @CodeAlpha.
- [ ] Submit through the CodeAlpha submission form shared in your WhatsApp group.

## Author
Add your name, internship details, and submission date here before publishing.
