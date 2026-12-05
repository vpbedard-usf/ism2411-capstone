"""
ISM2411 Capstone — IT Help Desk Tickets Analysis
Author: Vincent Bedard
Date:   December 6, 2026

Business Questions:
  1. [Your question 1]
  2. [Your question 2]
  3. [Your question 3]

AI Disclosure: I had Claude help me create a skeleton for a Readme for the Github page.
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
# [State your question in a comment]
# [Your analysis code here]
# [Your chart code here — with title, axis labels, savefig, show]
# [Write a one-sentence finding in a comment]

# ── 6. BUSINESS QUESTION 2 ────────────────────────────────────
# [State your question]
# [Analysis + chart]

# ── 7. BUSINESS QUESTION 3 ────────────────────────────────────
# [State your question]
# [Analysis + chart]

# ── 8. SAVE CLEAN DATA ────────────────────────────────────────
df.to_csv("data/clean_data.csv", index=False)
print("\nCapstone complete. Clean data saved to data/clean_data.csv")