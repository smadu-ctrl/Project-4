# Reddit Analytics Application

This project is a capstone application for the Information Science domain. 
It analyzes Reddit posts, categorizes them, calculates engagement scores, 
and visualizes trends over time. The main goal is to provide actionable 
insights into post popularity and category trends, supporting research 
and decision-making in social media analytics.

Domain Problem:
How can social media data, specifically Reddit posts, be analyzed and categorized
to understand engagement trends, topic popularity, and sentiment over time?

Team Members:
- Sharon Madu (Co-Developer, Data Integration, Documentation)
- Yvette Bassacque Mpay ( Co-Developer, Testing, )

Contributions:
- Code architecture, OOP design, CSV/JSON persistence: Sharon Madu
- Data cleaning, trend analysis, visualization: Yvette Bassacque Mpay
- Testing and validation: Sharon/Yvette
- README and technical documentation: Sharon/Yvette


Set up and installation: 
## Requirements
- Python 3.9+
- Libraries: pandas, matplotlib, json, csv, datetime, re, statistics
- Optional: Jupyter Notebook for interactive visualization

## Installation
1. Clone the repository:
   git clone <repo_url>
2. Navigate to project directory:
   cd reddit_analytics_app
3. Install dependencies:
   pip install -r requirements.txt


Basic usage:

## Running the App
1. Place your sample CSV file (e.g., sample_posts.csv) in the `data/` folder.
2. In terminal or VS Code, run:
   python reddit_analytics_app.py

## Example
- Load CSV data
- Categorize posts
- Compute engagement
- Generate reports (CSV, JSON)
- Summarize findings

Output: 
- `output/semester_summary.csv`
- `output/semester_summary.json`
- Console summary report

run tests: 

python -m unittest discover tests
