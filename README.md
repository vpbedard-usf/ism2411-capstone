ISM2411 Capstone — IT Help Desk Ticket Analysis

Capstone video

<sub>▶ Click the thumbnail to watch my 5-minute walkthrough on YouTube.</sub>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=140&section=header" width="100%" alt=""> <div align="center">

Show Image Show Image Show Image Show Image

What breaks most, how fast do we fix it, and what does slow service cost?

Vince [Last Name]  ·  ISM2411 Python for Business  ·  USF Muma College of Business  ·  [Month DD, YYYY]

Overview Questions Findings Cleaning How to Run Structure AI Disclosure

<table> <tr> <td align="center"><h2>5,000</h2>raw tickets</td> <td align="center"><h2>[X]</h2>clean rows</td> <td align="center"><h2>[N]</h2>business questions</td> <td align="center"><h2>[N]</h2>charts</td> </tr> </table> </div> <br>

<a name="overview"></a> <img src="https://capsule-render.vercel.app/api?type=rect&color=0:0f2027,50:203a43,100:2c5364&height=48&section=header&text=Overview&fontSize=24&fontColor=ffffff&fontAlignY=55" width="100%" alt="Overview">

This project analyzes about 5,000 support tickets from a fictional IT services company that bills its business clients per ticket. The raw file is intentionally messy, so the work has two halves: cleaning it carefully, then using it to answer real business questions.

	
Dataset	IT Help Desk Tickets, one row per support ticket
Business model	Clients are billed per ticket, so slow service has a real cost
Raw size	5,000 rows × 9 columns
Clean size	[X] rows × [Y] columns
Tools	Python, pandas, matplotlib, seaborn

[!IMPORTANT] The headline: [One sentence stating your single most important finding, with a number.]

Raw CSV5,000 ticketsCleandates, money, typos,duplicatesDerivenew columnsAnalyzeanswer the questionsChartssaved as PNGsReportPDF
<!-- TODO: write the headline above in your own words after your analysis is finished. --> <br>

<a name="questions"></a> <img src="https://capsule-render.vercel.app/api?type=rect&color=0:0f2027,50:203a43,100:2c5364&height=48&section=header&text=Business%20Questions&fontSize=24&fontColor=ffffff&fontAlignY=55" width="100%" alt="Business Questions">

[Your question 1]
[Your question 2]
[Your question 3]
[Optional question 4]
[Optional question 5]
<br>

<a name="findings"></a> <img src="https://capsule-render.vercel.app/api?type=rect&color=0:0f2027,50:203a43,100:2c5364&height=48&section=header&text=Key%20Findings&fontSize=24&fontColor=ffffff&fontAlignY=55" width="100%" alt="Key Findings">

#	Question	Finding (with numbers)	Chart
1	[Q1 in short form]	[e.g. "Category X made up Y% of tickets, vs. Z% for Category W"]	View
2	[Q2 in short form]	[Finding]	View
3	[Q3 in short form]	[Finding]	View
Featured chart
<p align="center"> <img src="YOUR_FOLDER/charts/your_best_chart.png" width="85%" alt="Describe your chart here"> <br> <sub><i>[One sentence saying what this chart shows and why it matters.]</i></sub> </p>

[!IMPORTANT] Recommendation: [At least one business recommendation: what should the company do differently because of what you found?]

<br>

<a name="cleaning"></a> <img src="https://capsule-render.vercel.app/api?type=rect&color=0:0f2027,50:203a43,100:2c5364&height=48&section=header&text=Data%20Cleaning&fontSize=24&fontColor=ffffff&fontAlignY=55" width="100%" alt="Data Cleaning">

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
text
Raw shape:    (5000, 9)
Clean shape:  ([X], [Y])
<details> <summary><b>🔧 Example: converting money stored as text</b></summary>
python
# "$1,299.00" -> 1299.0   and   "-$45.00" -> -45.0
df["column_name"] = (
    df["column_name"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)
<!-- Swap in your real column name and delete this block if you would rather not show code here. --> </details> <br>

<a name="how-to-run"></a> <img src="https://capsule-render.vercel.app/api?type=rect&color=0:0f2027,50:203a43,100:2c5364&height=48&section=header&text=How%20to%20Run&fontSize=24&fontColor=ffffff&fontAlignY=55" width="100%" alt="How to Run">

bash
pip install pandas matplotlib seaborn
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO/YOUR_FOLDER
python capstone_yourname.py

The script reads data/capstone_it_helpdesk.csv, cleans it, saves every chart to charts/, and writes data/clean_data.csv. It runs top to bottom with no extra setup.

<details> <summary><b>▶ What you should see in the terminal</b></summary>
text
Raw shape: (5000, 9)
...
Clean shape: ([X], [Y])
...
Capstone complete. Clean data saved to data/clean_data.csv
</details> <!-- Using a notebook instead? Swap the last command for: jupyter notebook capstone_yourname.ipynb --> <br>

<a name="structure"></a> <img src="https://capsule-render.vercel.app/api?type=rect&color=0:0f2027,50:203a43,100:2c5364&height=48&section=header&text=Repository%20Structure&fontSize=24&fontColor=ffffff&fontAlignY=55" width="100%" alt="Repository Structure">

text
YOUR_REPO/
├── YOUR_FOLDER/
│   ├── charts/                        # one PNG per chart
│   ├── data/
│   │   ├── capstone_it_helpdesk.csv   # raw dataset
│   │   └── clean_data.csv             # output of the cleaning step
│   ├── capstone_yourname.py           # full analysis script
│   └── YOUR_REPORT.pdf                # 1–2 page written report
├── .gitignore
└── README.md                          # you are here
<br>

<a name="ai-disclosure"></a> <img src="https://capsule-render.vercel.app/api?type=rect&color=0:0f2027,50:203a43,100:2c5364&height=48&section=header&text=AI%20Disclosure&fontSize=24&fontColor=ffffff&fontAlignY=55" width="100%" alt="AI Disclosure">

[!NOTE] I used [AI tool name] for: [be specific, e.g. "formatting this README" and/or "looking up pandas / matplotlib syntax"].

I did not use AI to choose my business questions, interpret my findings, or write my report.

<!-- Edit this so it matches exactly what you did. The assignment requires an accurate disclosure. --> <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=120&section=footer" width="100%" alt=""> <div align="center"><sub>Built for ISM2411 · Python for Business · USF Muma College of Business</sub></div>
