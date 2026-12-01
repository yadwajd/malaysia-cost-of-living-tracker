import pandas as pd

df = pd.read_csv("../fuelprice.csv")
print(df.head())
print(df.columns)
print(df.dtypes)