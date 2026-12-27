# E-Commerce Business Analysis

## End-to-End E-Commerce Data Analysis Project

An end-to-end Data Analytics project focused on analyzing e-commerce sales, customer behavior, product performance, and profitability to generate meaningful business insights.

This project uses Excel, SQL, Python, Power BI, and Statistics to transform raw data into actionable business insights.

---

## Project Objectives

- Analyze overall e-commerce sales and profit performance.
- Identify top-performing product categories and sub-categories.
- Analyze regional sales and profitability.
- Identify top customers and best-selling products.
- Detect loss-making products.
- Perform statistical analysis to understand business trends.
- Build an interactive Power BI dashboard.
- Generate actionable business recommendations.

## Tools & Technologies

| Tool | Purpose |
|---|---|
| Microsoft Excel | Data Cleaning, Analysis and Dashboard |
| MySQL | Database Management and SQL Queries |
| Python | Data Analysis and Automation |
| Pandas | Data Manipulation and Analysis |
| NumPy | Numerical Operations |
| SciPy | Statistical Analysis |
| Power BI | Interactive Business Dashboard |
| Statistics | Descriptive Statistics and Correlation Analysis |
| Git & GitHub | Version Control and Project Hosting |

## Dataset Information

- Dataset Name: Sample Superstore
- Total Records: 9,994
- Total Columns: 21
- Data Format: Excel (.xlsx) and CSV
- Data Quality: No missing values and no duplicate records found during cleaning.

### Dataset Columns

Row ID, Order ID, Order Date, Ship Date, Ship Mode, Customer ID, Customer Name, Segment, Country, City, State, Postal Code, Region, Product ID, Category, Sub-Category, Product Name, Sales, Quantity, Discount, Profit.

### Dataset Source

[Kaggle - Sample Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)


## Project Features

### 1. Excel Analysis
- Data Cleaning and Formatting
- Sales and Profit Calculations
- KPI Analysis
- Excel Dashboard with Charts

### 2. SQL Analysis
- MySQL Database Creation
- Data Import using Python
- Business Analysis Queries
- Category-wise and Region-wise Analysis
- Top Customers and Products Analysis

### 3. Python Analysis
- Dataset Loading using Pandas
- Statistical Analysis
- Mean, Median and Mode
- Standard Deviation
- Correlation Analysis
- Category-wise and Region-wise Analysis
- Top 10 Customers and Products
- Loss-Making Products Analysis
- CSV Report Generation

### 4. Power BI Dashboard
- Total Sales KPI
- Total Profit KPI
- Total Orders KPI
- Category-wise Sales
- Region-wise Sales
- Monthly Sales Trend
- Top 10 Products
- Interactive Slicers

## Key Business Insights

- Total Sales: $2,297,200.86
- Total Profit: $286,397.02
- Total Orders: 5,009

### Category Insights
- Technology generated the highest sales and profit.
- Office Supplies generated strong overall profitability.
- Furniture had comparatively low total profit.

### Regional Insights
- West recorded the highest sales and profit.
- East was the second-highest region by sales.
- South recorded the lowest sales.

### Product Insights
- Canon imageCLASS 2200 Advanced Copier was the top product by sales.
- Sean Miller was the highest-sales customer.
- Cubify CubeX 3D Printer Double Head had the highest product-level loss.

### Statistical Insights
- Sales and Profit correlation: 0.479
- Profit and Discount correlation: -0.219

Note: Correlation indicates association, not causation.

## Project Folder Structure

E-Commerce-Business-Analysis/
│
├── data/
│   └── raw/
│       └── cleaned/
│           └── Superstore_Cleaned.xlsx
│
├── excel/
│
├── sql/
│   ├── Superstore_SQL.csv
│   └── business_analysis_queries.sql
│
├── python/
│   ├── import_excel_to_mysql.py
│   └── statistical_analysis.py
│
├── powerbi/
│   └── Ecommerce_Business_Dashboard.pbix
│
├── reports/
│   ├── statistical_summary.csv
│   └── business_insights.txt
│
└── README.md







