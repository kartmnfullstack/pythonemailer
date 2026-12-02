from db import DB
import pandas as pd

def insert(filename):
    df = pd.read_csv(filename)
    data_to_add = df[["name", "age", "country", "email"]].values.tolist()
    date_ob = DB()
    date_ob.insertmany(data_to_add)
