import pandas as pd
import os
from pathlib import Path

#Task:1 Exception Handling
try:
    df = pd.read_csv("missing_file.csv")
except FileNotFoundError:
    print("File does not exist.")

try:
    df = pd.read_csv("data.csv")
except Exception as e:
    print("Something went wrong:", e)

#Task 2: Working Directory & File Paths (Real-World Skill)
print(os.getcwd())
os.chdir("File")
print(os.getcwd())

file_path = Path("File") / "data.csv"
df = pd.read_csv(file_path)
print(df)

#Task 3: Data Validation
print(df.shape)
print(df.info())
print(df.isna().sum())
print(df.dtypes)


#Task 4: JSON Normalization
import json
data = {
    "user": {
        "name": "Alice",
        "scores": [80, 90, 85]
    }
}

print(pd.json_normalize(data))


#Task 5: Automating File Processing
folder_path = Path("File")
dfs = []

# 1. Loop over all CSV files in the folder
for file in folder_path.glob("*.csv"):
    df = pd.read_csv(file)  #reading each file
    dfs.append(df)
if dfs:
    combined_df = pd.concat(dfs, ignore_index=True)  # Concatenate into one dataset
    print(combined_df)
else:
    print("No CSV files found.")