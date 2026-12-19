import pandas as pd
import numpy as np

df = pd.read_csv("_Data_Cleaning/titanic.csv")
print(df.head())
print(df.info())
print(df.isnull().sum())
df["Age"] = df["Age"].fillna(0)
df["Embarked"] = df["Embarked"].fillna("S")
df = df.drop_duplicates()
df["Age"] = df["Age"].astype(float)
print(df[df["Age"] > 30])
print(df.sort_values("Fare", ascending=False))
print(df.groupby("Pclass")["Fare"].mean())
arr = np.array([10, 20, 30])
print(arr * 2)
for x in arr:
    print(x * 2)
df.to_csv("cleaned_titanic.csv", index=False)
print("File saved successfully!")