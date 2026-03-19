import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import re
from pathlib import Path

# ---------------------------------------------------------
# PATHS
# ---------------------------------------------------------
project_path = Path("~/Desktop/Project/AI Funding Project").expanduser()
data_path = project_path
output_path = project_path  # Save PNGs here

print("Saving all graphs to:", output_path)

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------
df = pd.read_csv(data_path / "investments_VC.csv", encoding="latin1")
df.columns = df.columns.str.strip()

# ---------------------------------------------------------
# FILTER AI COMPANIES
# ---------------------------------------------------------
ai_keywords = [
    'artificial intelligence', 'machine learning', 'deep learning',
    'nlp', 'natural language processing', 'computer vision',
    'robotics', 'data science', 'predictive analytics', 'neural'
]
pattern = re.compile("|".join(ai_keywords), re.IGNORECASE)

ai_df = df[df['category_list'].str.contains(pattern, na=False)].copy()

# ---------------------------------------------------------
# CLEAN FUNDING COLUMN
# ---------------------------------------------------------
ai_df['funding_total_usd'] = pd.to_numeric(
    ai_df['funding_total_usd'].astype(str).str.replace(r'[,\s]', '', regex=True),
    errors='coerce'
)

ai_df = ai_df[ai_df['funding_total_usd'] > 0]

# ---------------------------------------------------------
# EXTRACT MAIN CATEGORY
# ---------------------------------------------------------
ai_df['main_category'] = ai_df['category_list'].str.split('|').str[1]

# ---------------------------------------------------------
# FORMATTER FOR USD
# ---------------------------------------------------------
def format_usd(x, pos):
    if x >= 1e9: return f'${x/1e9:.1f}B'
    if x >= 1e6: return f'${x/1e6:.0f}M'
    return f'${x/1e3:.0f}K'

fmt = mticker.FuncFormatter(format_usd)
COLOR = "#1B3A6B"

# ---------------------------------------------------------
# 1. COUNTRY FUNDING PLOT
# ---------------------------------------------------------
country_funding = (
    ai_df.groupby("country_code")["funding_total_usd"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))
country_funding.plot(kind="bar", color=COLOR)
plt.title("Top 10 Countries by AI Funding")
plt.ylabel("Total Funding")
plt.gca().yaxis.set_major_formatter(fmt)
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(output_path / "country_funding.png", dpi=150)
plt.close()
print("Saved: country_funding.png")

# ---------------------------------------------------------
# 2. FUNDING BY ROUND
# ---------------------------------------------------------
rounds = ['round_A', 'round_B', 'round_C', 'round_D', 'round_E']
round_means = ai_df[rounds].replace(0, pd.NA).mean()

plt.figure(figsize=(10, 6))
round_means.plot(kind="bar", color=COLOR)
plt.title("Average Funding by Round")
plt.xticks(ticks=range(5), labels=['A', 'B', 'C', 'D', 'E'])
plt.gca().yaxis.set_major_formatter(fmt)
plt.tight_layout()

plt.savefig(output_path / "round_funding.png", dpi=150)
plt.close()
print("Saved: round_funding.png")

# ---------------------------------------------------------
# 3. YEARLY TREND PLOT
# ---------------------------------------------------------
df2 = pd.read_csv(data_path / "newly-funded-artificial-intelligence-companies.csv")
yearly = df2.groupby("Year")["Newly founded AI companies"].sum()

plt.figure(figsize=(12, 6))
yearly.plot(kind="line", marker="o", color=COLOR)
plt.title("Newly Funded AI Companies per Year")
plt.tight_layout()

plt.savefig(output_path / "yearly_trend.png", dpi=150)
plt.close()
print("Saved: yearly_trend.png")

# ---------------------------------------------------------
# 4. SECTOR FUNDING PLOT
# ---------------------------------------------------------
exclude = ['Colleges', 'Universities', 'Education']

sector_funding = (
    ai_df.groupby("main_category")["funding_total_usd"]
    .sum()
    .drop(exclude, errors="ignore")
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))
sector_funding.plot(kind="bar", color=COLOR)
plt.title("Top 10 AI Sectors by Total Funding")
plt.ylabel("Total Funding")
plt.gca().yaxis.set_major_formatter(fmt)
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(output_path / "sector_funding.png", dpi=150)
plt.close()
print("Saved: sector_funding.png")

print("\nAll graphs saved successfully!")
