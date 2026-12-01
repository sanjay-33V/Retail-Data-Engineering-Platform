# Retail Data Engineering & Analytics Platform

## Project Overview

This project demonstrates an end-to-end retail data engineering pipeline that processes retail sales data through Bronze, Silver, and Gold layers, stores aggregated data in PostgreSQL, and visualizes business insights using Power BI.

The pipeline is orchestrated using Apache Airflow.

## Project Architecture

```text
Retail Sales Data
       |
       v
Bronze Layer
(Raw Data Ingestion)
       |
       v
Silver Layer
(Data Cleaning & Transformation)
       |
       v
Gold Layer
(Aggregated Sales Data)
       |
       v
PostgreSQL
(Retail Warehouse)
       |
       v
Power BI
(Interactive Dashboard)
```

## Technologies Used

- Python
- Apache Airflow
- PostgreSQL
- SQL
- Power BI
- Ubuntu / WSL
- Git and GitHub

## Data Pipeline

### 1. Bronze Layer
Ingests the raw retail sales data into the pipeline.

### 2. Silver Layer
Cleans and transforms the raw data for analysis.

### 3. Gold Layer
Creates aggregated sales data for business reporting.

### 4. PostgreSQL
Stores the Gold data in the following tables:

- `city_sales`
- `product_sales`

### 5. Power BI
Connects to PostgreSQL and presents retail sales data through an interactive dashboard.

## Apache Airflow Workflow

The pipeline is orchestrated using an Airflow DAG named:

`retail_data_pipeline`

The workflow contains the following tasks:

1. `bronze_ingestion`
2. `bronze_to_silver`
3. `silver_to_gold`
4. `gold_to_postgres`

The DAG was successfully executed, and the Gold data was verified in PostgreSQL.

## Project Screenshots

### Successful Airflow DAG

![Airflow DAG Success](screenshots/airflow_dag_success.png)

### PostgreSQL Product Sales Table

![PostgreSQL Product Sales](screenshots/postgresql_product_sales.png)

### Power BI Dashboard

![Power BI Dashboard](screenshots/powerbi_dashboard.png)

## Key Features

- Automated data pipeline orchestration using Apache Airflow
- Bronze, Silver, and Gold data processing layers
- Retail sales data aggregation
- PostgreSQL data warehouse integration
- Interactive Power BI dashboard
- Product-wise and city-wise sales analysis

## Business Insights

The Power BI dashboard provides insights into:

- Total sales
- Total quantity sold
- Product-wise sales performance
- City-wise sales performance
- Category-wise sales
- Product quantity comparison

## Project Outcome

Successfully developed and executed an end-to-end retail data engineering pipeline from raw data ingestion to business intelligence reporting.

The project demonstrates practical skills in data ingestion, data transformation, workflow orchestration, SQL, data warehousing, and data visualization.

## Author

Data Engineering Project
# Retail-Data-Engineering-Platform
