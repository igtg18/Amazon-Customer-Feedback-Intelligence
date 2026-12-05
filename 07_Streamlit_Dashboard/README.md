# Streamlit Dashboard

## Project Overview

The **AI-Powered Customer Feedback Intelligence & Insight Generation System** includes an interactive dashboard developed using Python, Streamlit, Pandas, and Plotly.

The dashboard transforms Amazon customer review analysis into visual insights that help identify customer satisfaction patterns, category-level sentiment, product concerns, and potential business improvement areas.

The current dashboard uses a static summary snapshot generated from previously completed SQL analysis.

## Dashboard Features

### 1. Executive Overview
- Displays selected review counts and average customer ratings.
- Shows the total number of unique products and customers.
- Visualizes average ratings across product categories.
- Compares review volumes across categories.
- Provides a category performance summary.

### 2. Category Analysis
- Compares customer ratings and review volumes.
- Displays positive, neutral, and negative sentiment distributions.
- Provides category-wise sentiment comparison.
- Highlights missing sentiment labels in the Grocery category.

### 3. Customer Feedback Analysis
Includes two sections:

**Positive Feedback**
- Identifies categories with higher positive sentiment.
- Compares positive sentiment percentages.
- Highlights opportunities to understand customer satisfaction.

**Negative Feedback**
- Identifies categories with higher negative sentiment.
- Displays negative review counts and sentiment percentages.
- Visualizes available complaint keyword indicators, including:
  - Product quality
  - Product condition
  - Authenticity
  - Pricing

### 4. Product Insights
- Displays the total number of product records in the product master.
- Shows product-title validation status.
- Highlights the current limitations of product-level review drill-down.
- Outlines planned product-level analysis capabilities.

### 5. Business Recommendations
- Identifies the highest-rated and lowest-rated categories.
- Highlights categories with the highest negative sentiment.
- Provides recommendations related to product quality, condition, authenticity, pricing, and customer experience.

### 6. Seller / Brand / Manufacturer
- Demonstrates a proposed business-entity analysis interface.
- Provides illustrative seller, brand, and manufacturer comparisons.
- Includes example rating and sentiment visualizations.
- Explains how customer feedback can support business-level monitoring.

**Important:** The entity names and metrics on this page are fictional demonstration data. Actual seller, brand, and manufacturer mappings are not populated or verified in the project dataset.

### 7. Data Coverage & Limitations
- Summarizes the availability of different analysis areas.
- Highlights current project readiness.
- Documents limitations involving product-title validation, keyword indicators, entity mappings, and database connectivity.
- Distinguishes available analysis from planned functionality.

## Interactive Features

- Category-based filtering through the sidebar.
- Dynamic updates to review counts, average ratings, and visualizations based on selected categories.
- Interactive Plotly charts.
- Tab-based positive and negative feedback analysis.
- Floating Customer Feedback Assistant available across dashboard pages.
- Chat history maintained during the current application session.

**Customer Feedback Assistant:** The chat interface currently operates in demo mode using predefined category summaries. Gemini or another generative AI API is not connected.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive dashboard interface |
| Pandas | Data manipulation and analysis |
| Plotly Express | Interactive data visualizations |
| MySQL | Previous-stage data analysis and storage |

## Dataset Summary

| Metric | Value |
|---|---:|
| Total review records | 661,373 |
| Unique products | 255,351 |
| Unique customers | 423,006 |
| Product categories | 5 |

Categories covered:
- Books
- Grocery
- Ebook
- Beauty
- Electronics

## Project Limitations

- Dashboard values are based on a static summary snapshot from previous SQL analysis.
- Live MySQL connectivity is not implemented.
- Individual product-level review drill-down is not connected.
- Product-title mappings require further validation.
- Seller, brand, and manufacturer relationships are not populated with verified records.
- Complaint keyword counts represent mentions, not unique complaints or confirmed root causes.
- The floating chat assistant is a demonstration interface and does not use a live AI API.

## Installation & Execution

### Prerequisites
- Python installed on your system.
- Required Python libraries.

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Dashboard

```bash
streamlit run app.py
```

The application will open in your browser through the local Streamlit server.

## Project Outcome

The dashboard demonstrates how customer review data can be transformed into meaningful visual insights for category performance evaluation, customer sentiment analysis, complaint monitoring, and business decision-making.

It provides a foundation for future improvements, including live database integration, verified product-level analysis, populated business-entity relationships, and AI-powered customer feedback interaction.
