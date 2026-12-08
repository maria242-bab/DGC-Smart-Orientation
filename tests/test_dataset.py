import pandas as pd


df=pd.read_csv(
"dataset/students.csv"
)


print(df.head())

print(df.info())

print(df.isnull().sum())