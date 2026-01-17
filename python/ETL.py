import pandas as pd
import os
from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError,ProgrammingError

username="root"
password="Mani%408248"
host="localhost"
port=3306
database="etl_project"
file_path = "../datas"

engine = create_engine(
    f"mysql+mysqlconnector://{username}:{password}@{host}:{port}/{database}"
)
def read_table(table_name):
    try:
        return pd.read_sql(f"SELECT * FROM {table_name}", engine)
    except (OperationalError,ProgrammingError):
        return pd.DataFrame()

for file in sorted(os.listdir(file_path)):
    if not file.endswith(".csv"):
        continue

    print(f"Reading file : {file}")
    df = pd.read_csv(os.path.join(file_path, file))
    customer_data = df[["customer_id", "customer_name"]].drop_duplicates()
    product_data = df[["product_id", "product_name","price"]].drop_duplicates()

    #load
    existing_customer = read_table("customer_data")

    if existing_customer.empty:
        new_customer = customer_data
    else:
        merged_customer = pd.merge(
            customer_data,
            existing_customer,
            on=["customer_id", "customer_name"],
            how="left",
            indicator=True
        )

        new_customer = merged_customer[
            merged_customer["_merge"] == "left_only"
        ].drop(columns=["_merge"])


    if not new_customer.empty:
        new_customer.to_sql(
            "customer_data",
            engine,
            index=False,
            if_exists="append",
            chunksize=1000,
        )
        print("Successfully saved customer_data")

    existing_product = read_table("product_data")

    if existing_product.empty:
        new_product = product_data
    else:
        merged_product = pd.merge(
            product_data,
            existing_product,
            on=["product_id", "product_name"],
            how="left",
            indicator=True,
            suffixes=("","_db")
        )
        new_product = merged_product[
            merged_product["_merge"] == "left_only"
        ][["product_id", "product_name","price"]]

    if not new_product.empty:
        new_product.to_sql(
            "product_data",
            engine,
            index=False,
            if_exists="append",
            chunksize=1000
        )
        print("Successfully saved product_data")
    print("Successfully saved All data")