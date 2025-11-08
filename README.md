# E-commerce Data Warehouse Project

This project is a complete ELT (Extract, Load, Transform) pipeline built to analyze the Olist E-commerce dataset.

The pipeline extracts data from 9 source CSVs, loads it into a "raw" schema in a PostgreSQL warehouse, and then transforms the raw data into a clean, analytics-ready Star Schema.

---

### 🏁 Project Goal

The goal was to build a data warehouse that answers key business questions:
* Who are our best customers?
* What are our top-selling products and categories?
* What are our sales trends over time?

---

### 🛠️ Tech Stack

* **Language:** Python
* **Data Source:** Olist E-commerce Dataset (from Kaggle)
* **Data Warehouse:** PostgreSQL
* **Extract/Load:** Python, Pandas, and SQLAlchemy
* **Transformation:** SQL

---

### 📁 Repository Structure
.    
├── data/ (Source CSV files - not uploaded)     
├── sql/     
│   
└── build_analytics_tables.sql (SQL for creating the Star Schema)   
├── config.py (Ignored - Security reasons)  
├── load_raw_data.py (Python script for E-L)  
├── .gitignore (Files to be ignored by Git)  
└── README.md  

---

### 🚀 How to Run

1.  **Prerequisites:**
    * Python 3.x
    * PostgreSQL running locally

2.  **Clone the repo:**
    ```bash
    git clone [https://github.com/YOUR-USERNAME/ecommerce-data-warehouse.git](https://github.com/YOUR-USERNAME/ecommerce-data-warehouse.git)
    cd ecommerce-data-warehouse
    ```

3.  **Install dependencies:**
    ```bash
    pip install pandas sqlalchemy psycopg2-binary
    ```

4.  **Set up the database:**
    * Create a Postgres database (e.g., `ecomm_warehouse`).
    * Create a `config.py` file (see `load_raw_data.py` for required variables) with your database credentials.

5.  **Run the pipeline:**
    * Download the [Olist dataset from Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) and place the 9 CSVs in a `data/` folder.
    * **Run the EL (Extract-Load) script:**
        ```bash
        python load_raw_data.py
        ```
    * **Run the T (Transform) script:** Connect to your database and run the queries in `sql/build_analytics_tables.sql` to create the final `analytics` schema.

---

### 🌟 Future Work

* [ ] Orchestration (Apache Airflow): Integrate Apache Airflow to create a formal DAG (Directed Acyclic Graph). This will automate the entire pipeline, schedule it to run daily, and handle error retries and logging.

* [ ] Containerization (Docker): Containerize the pipeline (Python, Postgres, Airflow) using Docker and docker-compose. This makes the project fully reproducible on any machine with a single command.

* [ ] Data Transformation (dbt): Port the SQL transformation logic from the sql/ folder into a dbt (Data Build Tool) project. This is the industry standard for managing, testing, and documenting data transformations.

* [ ] Data Quality & Testing: Implement data quality checks within the pipeline. This could be done with dbt tests (e.g., not_null, unique) or by adding a dedicated Great Expectations checkpoint to validate the raw or final data.

* [ ] BI Dashboard (Visualization): Connect a Business Intelligence tool like Looker Studio (free) or Power BI to the final analytics.fact_orders table. Create a simple dashboard to visually answer the project's core business questions.

* [ ] Incremental Loading: Modify the load_raw_data.py script to load data incrementally instead of using if_exists='replace'. This would involve checking for the latest data (e.g., by date) and only loading new or updated records, which is a much more efficient, real-world pattern.

* [ ] Cloud Deployment: Migrate the local project to a cloud provider. For example, using GCP (Google Cloud Platform):  
* Data Source -> Store CSVs in a Google Cloud Storage (GCS) bucket.
* Data Warehouse -> Load data into BigQuery (GCP's serverless data warehouse) or use Cloud SQL for PostgreSQL.
* Airflow -> Cloud Composer (GCP's managed Airflow service).
