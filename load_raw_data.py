import pandas as pd
from sqlalchemy import create_engine
import os
from config import DB_USER, DB_PASS, DB_HOST, DB_PORT, DB_NAME

# Create the SQLAlchemy connection engine
engine = create_engine(f'postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}')

# --- File Paths ---
# Retrieving the filenames on the 'data' folder
data_dir = 'data'
files_to_load = [file for file in os.listdir(data_dir) if file.endswith('.csv')]

# --- ETL Process ---
print("Starting raw data loading process...")
for file_name in files_to_load:
    file_path = os.path.join(data_dir, file_name)

    # Get table name from file name (e.g., 'olist_orders_dataset.csv')
    table_name = file_name.replace('.csv', '').replace('olist_', '').replace('_dataset', '')

    print(f"Loading {file_name} into raw.{table_name}...")
    
    # Extract: Read CSV into a pandas DataFrame
    df = pd.read_csv(file_path)

    # Load: Write DataFrame to SQL table in 'raw' schema
    df.to_sql(
        table_name,
        engine,
        schema='raw',
        if_exists='replace', # Drops the table if it already exists
        index=False          # Do not write pandas index as a column
    )

print("Raw data loading process completed.")