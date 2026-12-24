# ZIPPTO NIGHT OWL 🌙

### Night-Time Delivery Profitability & Customer Behaviour Analysis

## Project Overview

Zippto Night Owl is a data analytics project developed for **India AI Open – Round 2 (Data Analyst Build)**.

The project evaluates the business performance of night-time food delivery operations, focusing on profitability, customer behaviour, delivery performance, refunds, and the impact of a free-delivery experiment.

## Live Demo

**Interactive Streamlit Dashboard:**

[https://zippto-night-owl-nandini-2026.streamlit.app/](https://zippto-night-owl-nandini-2026.streamlit.app/)

Explore the dashboard to understand night-time delivery performance through interactive visualisations and filters. It presents key business metrics, order trends, city-level comparisons, delivery performance, and profitability insights.

## Business Problem

Night-time delivery operations may increase customer convenience and order volumes, but they also introduce additional operational costs.

The objective is to determine whether night-time delivery is financially sustainable and identify opportunities to improve profitability.

## Project Objectives

- Analyse delivered orders and net GMV.
- Compare night-time and daytime order performance.
- Calculate contribution margin per order.
- Identify cities with the highest night-time losses.
- Evaluate night customer repeat behaviour.
- Analyse refund rates.
- Measure the impact of the free-delivery experiment.
- Provide actionable business recommendations.

## Dataset

The project uses the Zippto Night Owl v1.1 dataset, containing:

- Orders data
- Customer information
- Store information
- Rider information
- Experiment assignments
- Rider hourly cost data
- Business cost configuration

## Methodology

1. Data cleaning and preprocessing
2. Duplicate and test-order handling
3. City name standardisation
4. UTC-to-IST timestamp conversion
5. Day and night order classification
6. Business metric calculation
7. City-wise profitability analysis
8. Experiment evaluation
9. Business insights and recommendations

**Night Definition:** 00:00–04:00 IST.

**Launch Date:** 28 September 2026.

## Business Questions

The analysis addresses 12 business questions covering:

1. Delivered orders after cleaning
2. Net GMV by city since launch
3. Night order share
4. Average order value: night vs day
5. On-time delivery performance
6. Contribution margin per order
7. City with the most negative night contribution margin
8. Night customer repeat rate
9. Refund rate: night vs day
10. Duplicate order rows removed
11. Raw rows with UTC timestamps
12. Free-delivery experiment performance

## Tools & Technologies

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Data Analysis and Visualisation

## Project Deliverables

- Exploratory data analysis
- Data cleaning and preprocessing
- Business metric calculations
- Visualisations
- City-wise profitability insights
- Experiment analysis
- Business recommendations
- Interactive Streamlit dashboard

## Repository Structure

```text
zippto-night-owl/
│
├── README.md
├── Zippto_Night_Owl_Analysis.ipynb
│
└── data/
    ├── orders.csv
    ├── customers.csv
    ├── stores.csv
    ├── riders.csv
    ├── experiment_assignment.csv
    ├── cost_rider_by_hour.csv
    ├── cost_sheet.json
    ├── questions.md
    └── README.md
```

## How to Run

1. Clone or download this repository.
2. Ensure Python and Jupyter Notebook are installed.
3. Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn
```

4. Open `Zippto_Night_Owl_Analysis.ipynb`.
5. Run all notebook cells.

## Conclusion

This project provides a data-driven evaluation of night-time delivery operations and helps identify profitability challenges, customer behaviour patterns, and opportunities for operational improvement.

---

**Project:** Zippto Night Owl  
**Competition:** India AI Open – Round 2  
**Track:** Data Analyst (Build)
