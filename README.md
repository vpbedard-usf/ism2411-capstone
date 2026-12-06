ISM2411 Capstone — IT Help Desk Ticket Analysis

[![Capstone Video](https://img.youtube.com/vi/Uk9qOprBtYU/0.jpg)](https://youtu.be/Uk9qOprBtYU)

Vincent Bedard  ·  ISM2411 Python for Business  ·  USF Muma College of Business  ·  December 6, 2026

<a name="overview"></a> <img src="https://capsule-render.vercel.app/api?type=rect&color=0:0f2027,50:203a43,100:2c5364&height=48&section=header&text=Overview&fontSize=24&fontColor=ffffff&fontAlignY=55" width="100%" alt="Overview">

This project analyzes about 5,000 support tickets from a fictional IT services company that bills its business clients per ticket. The raw file is intentionally messy, so the work has two halves: cleaning it carefully, then using it to answer real business questions.

1. What is our quarterly revenue trend for IT?
2. What ticket categories are taking the longest to resolve?
3. Is there a relationship between ticket resolution time and customer satisfaction?
<br>

<a name="how-to-run"></a> <img src="https://capsule-render.vercel.app/api?type=rect&color=0:0f2027,50:203a43,100:2c5364&height=48&section=header&text=How%20to%20Run&fontSize=24&fontColor=ffffff&fontAlignY=55" width="100%" alt="How to Run">
```
bash
pip install pandas matplotlib seaborn
git clone https://github.com/vpbedard-usf/ism2411-capstone.git
cd ism2411-capstone
python capstone_vincent_bedard.py
```
The script reads data/capstone_it_helpdesk.csv, cleans it, saves every chart to charts/, and writes data/clean_data.csv. It runs top to bottom with no extra setup.


<a name="ai-disclosure"></a> <img src="https://capsule-render.vercel.app/api?type=rect&color=0:0f2027,50:203a43,100:2c5364&height=48&section=header&text=AI%20Disclosure&fontSize=24&fontColor=ffffff&fontAlignY=55" width="100%" alt="AI Disclosure">

I had Claude Sonnet 5.5 help me create a skeleton for a Readme for the Github page. It also helped me with some of the data cleaning steps. I used GitHub Copilot to help with graphing.

I did not use AI to choose my business questions, interpret my findings, or write my report.

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=120&section=footer" width="100%" alt=""> <div align="center"><sub>Built for ISM2411 · Python for Business · USF Muma College of Business</sub></div>
