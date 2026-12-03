import requests
import pandas as pd

url = "https://api.data.gov.my/data-catalogue/?id=fuelprice"
response = requests.get(url)
print(response.status_code)

fuelprice_json = response.json()
df = pd.DataFrame(fuelprice_json)

df['date'] = pd.to_datetime(df['date'])
print("Duplicate rows:",df.duplicated(subset=["date", "series_type"]).sum())
df = df.drop_duplicates(subset=['date', 'series_type'])
print(df.isna().sum())
print("ron95 nulls:", df['ron95'].isna().sum())
print("ron97 nulls:", df['ron97'].isna().sum())
print("diesel nulls:", df['diesel'].isna().sum())

print(df.head())
print(df.dtypes)
print(df.shape)
print(df.columns)

level_df = df[df['series_type'] == 'level']
level_df['year'] = level_df['date'].dt.year

print("Average Prices:")
print(level_df.groupby('year')[['ron95', 'ron97', 'diesel']].mean().round(2))
