import pandas as pd
import numpy as np

#Using list
product_data=[['e-book', 2000], ['plants', 6000], ['Pencil', 3000]] # 2d list, similar to 2d array
indexes=[1,2,3]
columns_name=['product', 'unit_sold']
product_df = pd.DataFrame(data=product_data, index=indexes, columns=columns_name)
print(product_df)

#Using Dictionaries
product_data_new={'product': ['e-book', 'plants', 'Pencil'], 'unit_sold': [2000, 5000, 3000]}
product_df_new = pd.DataFrame(data=product_data_new)
print(product_df_new)


#Using numpy
products = np.array([['','product','unit_sold'], [1, 'E-book',2000],
                    [2, 'Plants', 6000], [3, 'Pencil', 3000]])

product_pf1 = pd.DataFrame(data=products[1:,1:],index=products[1:,0 ],
                          columns=products[0,1:])
print(product_pf1)

df = pd.read_csv('File/dirtydata.csv')
print(df.head(10))

#Info About the Data
print(df.info())
print(df.isna().sum())
print(df.duplicated())

#Remove Rows
new_df = df.dropna()
print(new_df.to_string())


#Replace Empty Values
df_new= df.fillna(130)
print(df_new.to_string())

#Replace Only For Specified Columns
df_rep= df["Calories"].fillna(130)
print(df_rep.to_string())

#Replace Using Mean, Median, or Mode
x = df["Calories"].mean()
print(x)
new_updated=df["Calories"].fillna(x, inplace = True)
print(new_updated)


#Using Median
x = df["Calories"].median()
print(x)
print(df["Calories"].fillna(x, inplace = True))

#Using mode
x = df["Calories"].mode()[0]
print(x)
print(df["Calories"].fillna(x, inplace = True))

#Data of Wrong Format
#Convert Into a Correct Format
df['Date'] = pd.to_datetime(df['Date'], format = 'mixed')  #since there is mixed date format we should use format
print(df.to_string())

#Removing rows if rows doesn't contain date data
print(df.dropna(subset=['Date'], inplace = True))


#Delete rows where "Duration" is higher than 120
for x in df.index:
  if df.loc[x, "Duration"] > 120:
    df.drop(x, inplace = True)
print(df.head())

#Discovering Duplicates
print(df.duplicated())   #The duplicated() method returns a Boolean values for each row

#Removing Duplicates
print(df.drop_duplicates(inplace = True))






