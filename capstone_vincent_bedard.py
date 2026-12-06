"""
ISM2411 Capstone — IT Help Desk Tickets Analysis
Author: Vincent Bedard
Date:   December 6, 2026

Business Questions:
  1. What is our quarterly revenue trend for IT?
  2. What ticket categories are taking the longest to resolve?
  3. Is there a relationship between ticket resolution time and customer satisfaction?

AI Disclosure: I had Claude Sonnet 5.5 help me create a skeleton for a Readme for the Github page. It also helped me with some of the data cleaning steps, but I did not use it to answer the business questions. GitHub Copilot helped with chart creation, but I did not use any other AI tools for this project.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ── 1. LOAD ───────────────────────────────────────────────────
DATA_FILE = "data/capstone_it_helpdesk.csv"
df = pd.read_csv(DATA_FILE)
print("Raw shape:", df.shape)
print(df.head())
df.info()
print(df.isnull().sum())
print(df.describe())

# ── 2. CLEAN ──────────────────────────────────────────────────
# Document every decision with a comment explaining WHY.

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Parse opened_date — coerce bad dates to NaT
df["opened_date"] = pd.to_datetime(df["opened_date"], errors="coerce", format="mixed")

# Drop rows missing essential identifiers
# Reason: cannot attribute revenue without an opened date
df = df.dropna(subset=["opened_date"])

# Fix billed_amount: strip "$" and ",", convert to float
df["billed_amount"] = df["billed_amount"].str.replace("$", "", regex=False)
df["billed_amount"] = df["billed_amount"].str.replace(",", "", regex=False).astype(float)

# Different column for credits (negative billed_amount)
# Reason: make credits a separate column instead of filtering them out
# Credits are still relevant to the analysis of revenue in billed_amount
df["is_credit"] = df["billed_amount"] < 0

# Remove impossible values that describe() reveals
# Reason: 9999 and 0 are placeholders for missing data, not real values
df = df[df["resolution_hours"] != 9999]
df = df[df["resolution_hours"] != 0]

# Fix category typos: case and spaces first, then the misspellings
# that value_counts() shows
df["category"] = df["category"].str.strip().str.title()
df["category"] = df["category"].replace(
    {"Hard Ware": "Hardware", "Netwrok": "Network"}
)

# Fill blanks in channel with "Unknown"
# Reason: channel is a categorical variable, and we want to keep these rows in the analysis
# I am not filling blanks in satisfaction because it is a numeric variable and filling with a value would skew the analysis
df["channel"] = df["channel"].fillna("Unknown")

# Remove duplicates
# Reason: duplicates can skew analysis and are likely data entry errors
df = df.drop_duplicates()
print("Clean shape:", df.shape)
print(df.describe())
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# ── 3. DERIVED COLUMNS ────────────────────────────────────────
df["month"] = df["opened_date"].dt.month
df["quarter"] = df["opened_date"].dt.quarter

# ── 4. DESCRIPTIVE SUMMARY ───────────────────────────────────
print("\nDescriptive stats (clean):")
print(df.describe())
print("\nRevenue by category:")
print(df.groupby("category")["billed_amount"].sum().sort_values(ascending=False))

# ── 5. BUSINESS QUESTION 1 ────────────────────────────────────
# What is our quarterly revenue trend for IT?

df_quarterly_revenue = df.groupby("quarter")["billed_amount"].sum().reset_index()
print("\nQuarterly revenue trend:")
print(df_quarterly_revenue)

plt.figure(figsize=(4, 5))
plt.plot(df_quarterly_revenue["quarter"], df_quarterly_revenue["billed_amount"], marker="o")
plt.title("Quarterly Net Billed Amount Trend for IT")
plt.xlabel("Quarter")
plt.ylabel("Net Billed Amount")
plt.tight_layout()
plt.savefig("charts/quarterly_revenue_trend.png")
plt.show()

# We had a huge spike in Q3, which was likely due to a large project or contract that was completed during that quarter.

# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# What ticket categories are taking the longest to resolve?

res = df.groupby("category")["resolution_hours"].mean().sort_values(ascending=False).reset_index()
print("\nAverage resolution time by category:")
print(res)

plt.figure(figsize=(9, 5))
sns.barplot(x="category", y="resolution_hours", data=res)
plt.title("Average Resolution Time by Ticket Category")
plt.xlabel("Ticket Category")
plt.ylabel("Average Resolution Time (hours)")
plt.tight_layout()
plt.savefig("charts/avg_resolution_time_by_category.png")
plt.show()

# Security, hardware and network tickets take the longest to resolve, which may indicate that these issues are more complex or require specialized knowledge.

# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# Is there a relationship between ticket resolution time and customer satisfaction?

rating = df.groupby("resolution_hours")["satisfaction"].mean().reset_index()
print("\nAverage satisfaction by resolution time:")
print(rating)

plt.figure(figsize=(9, 5))
sns.scatterplot(x="resolution_hours", y="satisfaction", data=rating)
plt.title("Average Satisfaction by Resolution Time")
plt.xlabel("Resolution Time (hours)")
plt.ylabel("Average Satisfaction Rating")
plt.tight_layout()
plt.savefig("charts/avg_satisfaction_by_resolution_time.png")
plt.show()

# There is a negative correlation between resolution time and customer satisfaction, which suggests that longer resolution times lead to lower satisfaction ratings.

# ── 8. SAVE CLEAN DATA ────────────────────────────────────────
df.to_csv("data/clean_data.csv", index=False)
print("\nCapstone complete. Clean data saved to data/clean_data.csv")