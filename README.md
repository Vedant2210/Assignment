# Fullstack Data Pipeline & Analytics Dashboard

## Overview

This project implements an **end-to-end data pipeline and analytics dashboard** built using **Python, Pandas, FastAPI, and Chart.js**.
The system performs data ingestion, cleaning, transformation, analysis, and visualization through a lightweight full-stack web application.

The goal of this project is to simulate a **real-world data engineering and analytics workflow**, where raw transactional data is processed into meaningful business insights and exposed through REST APIs and an interactive dashboard.

---

# Project Architecture

Raw Data → Data Cleaning → Data Analysis → REST API → Web Dashboard

The pipeline consists of three main stages:

1. **Data Cleaning**
2. **Data Merging & Business Analysis**
3. **Fullstack Dashboard for Visualization**

---

# Project Structure

```
assignment/

clean_data.py
analyze.py
README.md

backend/
   main.py
   requirements.txt

frontend/
   index.html

data/
   raw/
      customers.csv
      orders.csv
      products.csv

   processed/
      customers_clean.csv
      orders_clean.csv
      monthly_revenue.csv
      top_customers.csv
      category_performance.csv
      regional_analysis.csv
```

---

# Technologies Used

Backend & Data Processing

* Python 3.9+
* Pandas
* NumPy
* FastAPI
* Uvicorn

Frontend

* HTML
* TailwindCSS
* Chart.js
* Fetch API

Tools

* Git
* GitHub

---

# Part 1 — Data Cleaning

The script `clean_data.py` processes raw datasets and prepares them for analysis.

### Customers Dataset Cleaning

* Remove duplicate rows based on **customer_id**
* Keep the most recent **signup_date**
* Standardize email addresses to lowercase
* Flag invalid emails using `is_valid_email`
* Parse signup dates into **YYYY-MM-DD**
* Remove leading/trailing whitespace
* Replace missing region values with **"Unknown"**

### Orders Dataset Cleaning

* Parse multiple date formats:

  * YYYY-MM-DD
  * DD/MM/YYYY
  * MM-DD-YYYY
* Remove rows where both **order_id and customer_id are null**
* Fill missing **amount** using median grouped by product
* Normalize order status values
* Create a derived column **order_year_month**

### Output Files

The cleaned datasets are saved to:

```
data/processed/customers_clean.csv
data/processed/orders_clean.csv
```

---

# Part 2 — Data Merging & Analysis

The script `analyze.py` merges datasets and generates business insights.

### Dataset Joins

* Left join orders with customers on **customer_id**
* Left join products with orders on **product_name**

### Analytical Outputs

#### Monthly Revenue Trend

Total revenue of completed orders grouped by month.

Output:

```
monthly_revenue.csv
```

#### Top Customers

Top 10 customers ranked by total completed order spend.

Output:

```
top_customers.csv
```

Includes:

* customer name
* region
* total spend
* churn flag

#### Category Performance

Product category analytics including:

* total revenue
* average order value
* order count

Output:

```
category_performance.csv
```

#### Regional Analysis

Regional performance metrics including:

* number of customers
* number of orders
* total revenue
* average revenue per customer

Output:

```
regional_analysis.csv
```

#### Churn Indicator

Customers are marked as **churned** if they have not placed a completed order in the past **90 days** relative to the latest order date.

---

# Part 3 — Fullstack Dashboard

A lightweight web application visualizes the generated analytics.

### Backend (FastAPI)

API Endpoints

```
GET /health
GET /api/revenue
GET /api/top-customers
GET /api/categories
GET /api/regions
```

Features

* Reads analytics CSV outputs
* Returns JSON responses
* CORS enabled for frontend access
* Error handling for missing files

### Frontend Dashboard

The frontend dashboard includes:

* Revenue Trend Line Chart
* Category Revenue Bar Chart
* Top Customers Table
* Region KPI summary cards

Charts are built using **Chart.js** and the UI is styled using **TailwindCSS**.

---

# Setup Instructions

## 1 Install Dependencies

```
pip install pandas fastapi uvicorn
```

---

## 2 Run Data Cleaning

```
python clean_data.py
```

---

## 3 Run Data Analysis

```
python analyze.py
```

This will generate the processed analytics datasets.

---

## 4 Start Backend Server

```
cd backend
uvicorn main:app --reload
```

The API will start at:

```
http://localhost:8000
```

---

## 5 Open Dashboard

Open the following file in your browser:

```
frontend/index.html
```

The dashboard will fetch data from the backend API and render analytics visualizations.

---

# Assumptions

* Missing order amounts are imputed using **median value per product**
* Only **completed orders** are considered for revenue analysis
* Product matching is performed using **orders.product = products.product_name**
* Churn is defined as **90 days without completed orders**

---

# Future Improvements

Potential improvements include:

* Adding search functionality to the customers table
* Implementing date range filters on revenue charts
* Dockerizing the backend service
* Adding automated unit tests using pytest
* Deploying the dashboard using a cloud platform

---

# Author

Vedant Nigam
B.Tech Computer Science Engineering
Bennett University
