# AI-Powered Customer Feedback Intelligence & Insight Generation System

An end-to-end customer feedback analytics project focused on extracting meaningful insights from Amazon customer reviews using Python, MySQL, SQL, and Streamlit.

## Project Overview

This project aims to analyze large volumes of Amazon customer feedback to understand customer satisfaction, identify recurring concerns, evaluate product categories, and generate actionable business insights.

The project follows a structured analytics workflow, from data collection and expansion to data cleaning, database integration, SQL analysis, and interactive dashboard development.

## Project Workflow

1. **Data Collection** – Collecting Amazon customer review data.
2. **Data Expansion** – Expanding and preparing the dataset for analysis.
3. **Data Cleaning** – Handling missing values, inconsistencies, and data quality issues.
4. **MySQL Integration** – Importing and organizing data in MySQL.
5. **SQL Analysis** – Performing structured queries and analytical investigations.
6. **Business Insights** – Identifying customer sentiment patterns and potential business improvement areas.
7. **Streamlit Dashboard** – Presenting analytical findings through interactive visualizations.
8. **Project Documentation** – Maintaining stage-wise documentation and screenshots.

## Dashboard Highlights

The Streamlit dashboard includes seven sections:

- Executive Overview
- Category Analysis
- Customer Feedback Analysis
- Product Insights
- Business Recommendations
- Seller / Brand / Manufacturer
- Data Coverage & Limitations

It also includes category filters, interactive charts, and a floating customer feedback assistant demonstration.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and application development |
| MySQL | Database management |
| SQL | Data analysis and validation |
| Pandas | Data manipulation |
| Streamlit | Dashboard development |
| Plotly | Interactive visualizations |
| GitHub | Project version control and documentation |

## Repository Structure

```text
Amazon-Customer-Feedback-Intelligence/
│
├── 01_Data_Collection/
├── 02_Data_Expansion/
├── 03_Data_Cleaning/
├── 04_MySQL_Integration/
├── 05_SQL_Analysis/
├── 06_Business_Insights/
├── 07_Streamlit_Dashboard/
│   ├── screenshots/
│   ├── screenshots_updated/
│   ├── README.md
│   ├── app.py
│   └── requirements.txt
│
├── 08_Project_Documentation/
│
└── README.md
```

## Dataset Summary

| Metric | Value |
|---|---:|
| Total review records | 661,373 |
| Unique products | 255,351 |
| Unique customers | 423,006 |
| Product categories | 5 |

Categories: Books, Grocery, Ebook, Beauty, and Electronics.

## Current Implementation Notes

- Dashboard metrics are based on a static summary snapshot from previous SQL analysis.
- Live MySQL connectivity is not currently implemented in the dashboard.
- Product-level review drill-down and product-title validation require further work.
- Seller, brand, and manufacturer examples in the dashboard are illustrative demo data, not verified dataset relationships.
- The floating chat assistant is a demo interface and is not connected to a live generative AI API.

## Project Objective

To demonstrate how customer feedback data can be transformed into structured analytics and visual business insights, helping identify customer satisfaction trends, product concerns, and opportunities for improvement.
