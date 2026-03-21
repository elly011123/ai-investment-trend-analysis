# AI Industry Investment Trend Analysis
 
Analysis of 350+ AI startup funding records to identify global investment trends by country, sector, funding stage, and year.
 
## Overview
 
This project analyzes venture capital investment patterns in the AI industry using two public datasets. By filtering and processing startup funding records, the analysis uncovers structural trends in how capital flows across geographies, sectors, and funding stages — with a focus on identifying emerging shifts in the global AI market.
 
AI tools (Claude, Microsoft Copilot) were used to interpret data patterns and derive actionable insights from the analysis.
 
## Datasets
 
| File | Description |
|------|-------------|
| `investments_VC.csv` | VC-backed startup funding records with country, category, and funding round data |
| `newly-funded-artificial-intelligence-companies.csv` | Yearly count of newly funded AI companies (2013–2024) |
 
## Key Findings
 
- **USA dominates globally** — U.S.-based AI startups received significantly more total funding than all other countries combined. Germany and the UK were the next closest, but at a fraction of the scale.
- **Analytics leads by sector** — Analytics and Predictive Analytics attracted the most total funding among AI sectors, followed by Real Time, Robotics, and Big Data Analytics.
- **Funding scales with round stage** — Average funding amounts grow progressively from Series A (~$5M) to Series E (~$51M), reflecting increasing investor confidence as companies mature.
- **Consistent long-term growth** — Newly funded AI companies grew from ~900 per year in 2013 to ~3,750 in 2024, with a brief dip in 2022 followed by a strong rebound driven by generative AI momentum.
 
## Visualizations
 
### Top 10 Countries by AI Funding
![Country Funding](country_funding.png)
 
### Average Funding by Round
![Round Funding](round_funding.png)
 
### Top 10 AI Sectors by Total Funding
![Sector Funding](sector_funding.png)
 
### Newly Funded AI Companies per Year
![Yearly Trend](yearly_trend.png)
 
## Tech Stack
 
- **Python 3**
- **pandas** — data loading, filtering, and aggregation
- **matplotlib** — chart generation and visualization
- **AI Tools** — Claude and Microsoft Copilot used for pattern interpretation and insight derivation
 
## How to Run
 
1. Clone the repository
   ```bash
   git clone https://github.com/your-username/ai-investment-trend-analysis.git
   cd ai-investment-trend-analysis
   ```
 
2. Install dependencies
   ```bash
   pip install pandas matplotlib
   ```
 
3. Run the analysis
   ```bash
   python ai_project.py
   ```
 
4. Output charts will be saved as PNG files in the project directory.
 
## Project Structure
 
```
ai-investment-trend-analysis/
├── ai_project.py                                        # Main analysis script
├── investments_VC.csv                                   # VC funding dataset
├── newly-funded-artificial-intelligence-companies.csv  # Yearly AI company dataset
├── country_funding.png                                  # Chart: top countries
├── round_funding.png                                    # Chart: funding by round
├── sector_funding.png                                   # Chart: top sectors
├── yearly_trend.png                                     # Chart: yearly trend
└── README.md
```
 
