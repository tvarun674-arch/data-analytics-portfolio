# Data Analytics Portfolio | Varun Tiwari

Four reproducible learning projects using synthetic data.

## Quick start
```sh
pip install -r requirements.txt
python generate_data.py
python 02_etl/etl.py
python 03_product/analyze.py
python 04_churn/train.py
```

## Projects
- [E-commerce analytics](01_ecommerce): regional and monthly revenue SQL. Load generated orders.csv into BigQuery analytics.orders, set order_date to DATE and replace YOUR_PROJECT in queries.sql. Import the table into Power BI for visualization.
- [ETL and dbt](02_etl): deduplicate orders, validate quantities, create fact and customer dimension tables. Configure a BigQuery dbt profile named analytics_portfolio and run dbt build from 02_etl after loading orders.
- [Product funnel](03_product): unique users by event and signup conversion. Generated events follow a sequential funnel; external Mixpanel integration is not configured.
- [Churn prediction](04_churn): logistic regression with a stratified holdout and classification report.

## Status
Source code and reproducible data generator are published. Cloud integrations and live dashboards are not deployed. Synthetic results are illustrative, not evidence of real business impact.
