# SPC Quality Control Charts

This project generates Statistical Process Control charts using Python.

## Objective

The objective of this project is to demonstrate how SPC charts can be used to monitor process stability and quality performance using sample process data.

## Charts Implemented

This project generates two SPC chart types:

1. X-bar and R chart
2. P chart

## Tools Used

- Python
- pandas
- matplotlib

## Files Included

- `spc_chart_generator.py` - Python script that calculates control limits and generates SPC charts
- `spc_sample_data.csv` - Sample process data
- `requirements.txt` - Python dependencies
- `xbar_r_chart.png` - Generated X-bar and R chart
- `p_chart.png` - Generated P chart
- `README.md` - Project documentation

## Dataset

The sample dataset includes:

- Sample ID
- Five process measurements per sample
- Units inspected
- Defective units

## X-bar and R Chart

The X-bar chart monitors the average process measurement for each sample.

The R chart monitors the range within each sample.

Control limits are calculated using standard SPC constants for subgroup size 5:

- A2 = 0.577
- D3 = 0
- D4 = 2.114

## P Chart

The P chart monitors the proportion of defective units in each sample.

The script calculates:

- Defect proportion
- Center line
- Upper control limit
- Lower control limit

## Error Handling

The script includes basic error handling for:

- Missing input file
- Missing required columns
- Non-numeric values
- Invalid inspected unit counts
- Defective units greater than units inspected

## How to Run

Create and activate a virtual environment:

    python3 -m venv venv
    source venv/bin/activate

Install dependencies:

    python -m pip install -r requirements.txt

Run the script:

    python spc_chart_generator.py

## Output

Running the script generates:

    xbar_r_chart.png
    p_chart.png

## Summary

This project demonstrates how SPC charts can be generated from sample quality data to monitor process variation and defect proportions.