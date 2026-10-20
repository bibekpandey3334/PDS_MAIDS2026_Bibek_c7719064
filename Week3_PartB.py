import pandas as pd
import numpy as np
import ssl
ssl._create_default_https_context = ssl._create_unverified_context
import seaborn as sns

df = sns.load_dataset('titanic')

#Task 1
print(df.head())
# print(df.shape)
# print(df.columns)
# print(df.head(5))
# print(df.isna().sum())
# # print(df.isnull().sum())
# print(df['age'] == df['age'].fillna(df['age'].median()))

#Task 3
# print(df.groupby('sex')['survived'].mean())
# print(df.groupby('class')['survived'].mean())
# print(df.groupby('embark_town')['survived'].mean())

#Task 4
# print(df.query("sex == 'female' and "class == 'first'))
# print(df[(df['sex'] == 'female') & (df['class'] == 'first')])
# female_count = len(df[(df['sex'] == 'female') & (df['pclass'] == 1)])
# print(female_count)

children = df[df['age'] < 16]
children_survival_rate = children['survived'].mean()