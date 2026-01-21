#!/usr/bin/env python
# coding: utf-8

# In[13]:


from tqdm.auto import tqdm
from sqlalchemy import create_engine
import pandas as pd


# In[ ]:


# In[ ]:


dtype = {
    "VendorID": int,
    "passenger_count": int,
    "trip_distance": float,
    "RatecodeID": int,
    "store_and_fwd_flag": str,
    "PULocationID": int,
    "DOLocationID": int,
    "payment_type": int,
    "fare_amount": float,
    "extra": float,
    "mta_tax": float,
    "tip_amount": float,
    "tolls_amount": float,
    "improvement_surcharge": float,
    "total_amount": float,
    "congestion_surcharge": float
}

parse_dates = [
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime"
]


def run():
    pg_user = 'root'
    pg_password = 'root'
    pg_root = 'root'
    pg_host = 'localhost'
    pg_db = 'ny_taxi'
    pg_port = 5432

    year = 2021
    month = 1
    chunkSize = 100000

    prefix = 'https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow/'

    engine = create_engine(
        f'postgresql://{pg_user}:{pg_password}@{pg_host}:{pg_port}/{pg_db}')

    df_iter = pd.read_csv(
        prefix + f'yellow_tripdata_{year}-{month:02d}.csv.gz',
        dtype=dtype,
        parse_dates=parse_dates,
        iterator=True,
        chunksize=chunkSize
    )

    target_table = 'yellow_taxi_data'

    first = True
    for chunk in tqdm(df_iter):
        if first:
            chunk.head(0).to_sql(name=target_table,
                                 con=engine, if_exists='replace')
            first = False
        else:
            chunk.to_sql(name=target_table, con=engine, if_exists='append')

            return


if __name__ == '__main__':
    run()
