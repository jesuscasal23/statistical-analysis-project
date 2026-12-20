# Hotel Booking Cancellations: Statistical Analysis

Project 2 of the AI Mastery Capstone (Data and Statistical Reasoning). The project asks whether bookings at a city hotel are cancelled more often than bookings at a resort hotel. The workflow covers data screening, descriptive statistics, four visual models and a chi-square test of independence with effect sizes and sensitivity checks.

**Dataset:** Hotel Booking Demand (Antonio, de Almeida & Nunes, 2019, *Data in Brief*, https://doi.org/10.1016/j.dib.2018.11.126). The CSV is the TidyTuesday copy: https://github.com/rfordatascience/tidytuesday/tree/master/data/2020/2020-02-11. It has 119,390 bookings and 32 columns and is saved here as `hotel_bookings.csv`.

## Files

- `analysis.ipynb`: the full analysis
- `module_summary.pdf`: written report with citations, in the course APA 7 template
- `module_summary.docx`: Word version of the same report
- `report/`: report text (`report_content.py`), the course APA 7 template, and the script that fills the template and exports the PDF with Pages on macOS (`.venv/bin/python report/apa_report.py .`)
- `hotel_bookings.csv`: the original dataset
- `figures/`: figures saved by the notebook
- `requirements.txt`: exact package versions (`pip freeze`)

## How to run

```bash
python3.15 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/jupyter notebook analysis.ipynb
```

Then choose **Kernel → Restart Kernel and Run All Cells**. Built and tested with Python 3.15, which the pinned package versions need.
