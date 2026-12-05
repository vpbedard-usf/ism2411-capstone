ISM2411 Capstone — IT Help Desk Ticket Analysis

Capstone video

<sub>▶ Click the thumbnail to watch my 5-minute walkthrough on YouTube.</sub>

Show Image Show Image Show Image Show Image Show Image

What breaks most, how fast do we fix it, and what does slow service cost?

Author: Vince [Last Name]  ·  Course: ISM2411 Python for Business, USF Muma College of Business  ·  Submitted: [Month DD, YYYY]

📌 Overview

This project analyzes about 5,000 support tickets from a fictional IT services company that bills its business clients per ticket. The raw file is intentionally messy, so the work has two halves: cleaning it carefully, then using it to answer real business questions.

After cleaning, I had [X] rows across [Y] [categories / clients / technicians].

The headline: [One sentence stating your single most important finding, with a number.]

<!-- TODO: write this in your own words after your analysis is finished. -->
❓ Business Questions
[Your question 1]
[Your question 2]
[Your question 3]
[Optional question 4]
[Optional question 5]
🔎 Key Findings
#	Question	Finding (with numbers)	Chart
1	[Q1 in short form]	[e.g. "Category X made up Y% of tickets, vs. Z% for Category W"]	View
2	[Q2 in short form]	[Finding]	View
3	[Q3 in short form]	[Finding]	View
Featured chart

Featured chart: replace with a short description

[One sentence saying what this chart shows and why it matters.]

Recommendation

[One short paragraph with at least one business recommendation: what should the company do differently because of what you found?]

🧹 Data Cleaning

The raw data had the same kinds of problems a real export has. Every decision is documented with a comment in the script.

Problem in the raw data	What I did	Why
Column names with spaces and capitals	[Standardized to lowercase_with_underscores]	[Reason]
Dates that won't parse (other formats, TBD, blanks)	[Your approach]	[Reason]
Money stored as text ("$1,299.00", "-$45.00")	[Your approach]	[Reason]
Negative amounts	[What they mean in this dataset and how you handled them]	[Reason]
Typos in a category column	[Case/spacing fix plus the misspellings you mapped]	[Reason]
Blank cells (one text column, one number column)	[Your approach]	[Reason]
Exact duplicate rows	[Your approach]	[Reason]
Impossible values found with describe()	[Your approach]	[Reason]

Raw shape: 5,000 rows × 9 columns  →  Clean shape: [X] rows × [Y] columns

🚀 How to Run
bash
pip install pandas matplotlib seaborn
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO/YOUR_FOLDER
python capstone_yourname.py

The script reads data/capstone_it_helpdesk.csv, cleans it, saves the charts to charts/, and writes data/clean_data.csv. It runs top to bottom with no extra setup.

<!-- Using a notebook instead? Swap the last line for: jupyter notebook capstone_yourname.ipynb -->
🗂️ Repository Structure
YOUR_REPO/
├── YOUR_FOLDER/
│   ├── charts/                    # one PNG per chart
│   ├── data/
│   │   ├── capstone_it_helpdesk.csv   # raw dataset
│   │   └── clean_data.csv             # output of the cleaning step
│   ├── capstone_yourname.py           # full analysis script
│   └── YOUR_REPORT.pdf                # 1–2 page written report
├── .gitignore
└── README.md
🤖 AI Disclosure

I used [AI tool name] for: [be specific, e.g. "formatting this README" and/or "looking up pandas / matplotlib syntax"].

I did not use AI to choose my business questions, interpret my findings, or write my report.

<!-- Edit this so it matches exactly what you did. The assignment requires an accurate disclosure. -->

<sub>Built for ISM2411 · Python for Business · USF Muma College of Business</sub>
