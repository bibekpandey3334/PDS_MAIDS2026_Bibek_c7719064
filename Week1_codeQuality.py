# Indentation
x=6;
if x > 5:
    print("Valid")


# String Formatting
name = "Alex"
print(f"Hello {name}")

# Task 1: Environment setup and print
print('Week 1 – Code Quality Lab')

# Task 2: Understanding Poor Code
def calc(a, b, c=[]):
    x = 0
    for i in a:
        if (i > 10):
            x = x + i
        else:
            x = x - 1
    if b == True: print("Result is:", x)
    return x


data = [1, 5, 12, 20, 3]
result = calc(data, True)
print(result)

#Task 3 :Reformatting Code
#1.	Use " Ctrl + Alt + L " --> to reformat the code


#Data Reading & Exploration using Built-in Datasets
import pandas as pd
import ssl
ssl._create_default_https_context = ssl._create_unverified_context
import seaborn as sns

iris = sns.load_dataset('iris')
print(iris.shape)
print(iris.head())
print(iris.columns)
print(iris.dtypes)
print(iris.info())

#Task 4: Data Selection and Indexing
print(iris.describe())
print(iris.iloc[0])                                    #it selects the first row of the dataframe
print(iris.iloc[10:20])                                #Selects rows from 10 to 20
print(iris[['sepal_length', 'petal_length']])          #Select two specific columns


#Task 5: Conditional Filtering
setosa_records = iris[iris['species'] == 'setosa']
print(setosa_records)                             #Records where species == 'setosa'

long_sepal_records = iris[iris['sepal_length'] > 5]            #Records where sepal_length > 5
print(long_sepal_records)

combined_records = iris[(iris['species'] == 'setosa') & (iris['sepal_length'] > 5)]
print(combined_records.head())

print(iris.isna().sum())

