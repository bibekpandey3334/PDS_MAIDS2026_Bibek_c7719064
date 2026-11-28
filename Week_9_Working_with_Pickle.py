# Save Model Using Pickle
import numpy as np
import pandas as pd
from sklearn import model_selection
from statistics import LinearRegression
from sklearn.linear_model import LogisticRegression
from sklearn.linear_model import LinearRegression
import pickle

dataframe = pd.read_csv('File/diabetes.csv')
array = dataframe.values
X = array[:,0:8]
Y = array[:,8]
test_size = 0.33
seed = 7
X_train, X_test, Y_train, Y_test = model_selection.train_test_split(X, Y, test_size=test_size, random_state=seed)
# Fit the model on training set
model = LogisticRegression(solver='lbfgs', max_iter=1000)
model.fit(X_train, Y_train)


# save the model to disk
filename = 'finalized_model.sav'
pickle.dump(model, open(filename, 'wb'))        # save the model file for reuse

loaded_model = pickle.load(open(filename, 'rb'))
result = loaded_model.score(X_test, Y_test)
print(result)

#Exercise Task 2
dataframe1 = pd.read_csv('File/AirQualityUCI.csv', sep=';', decimal=',')
dataframe1 = dataframe1.dropna(axis=1, how='all')    # empty trailing columns
dataframe1 = dataframe1.dropna(axis=0, how='all')    # empty trailing rows
dataframe1 = dataframe1.replace(-200, np.nan)        # -200 = missing

print(dataframe1.columns.tolist())
print(dataframe1.isna().sum())

# CHANGE: choose columns by name, leave out NMHC(GT), then drop rows with NaN
features = ['CO(GT)', 'PT08.S1(CO)', 'C6H6(GT)', 'PT08.S2(NMHC)',
            'NOx(GT)', 'PT08.S3(NOx)', 'NO2(GT)', 'T', 'RH', 'AH']
target = 'PT08.S4(NO2)'
dataframe1 = dataframe1[features + [target]].dropna()
print("Rows left:", len(dataframe1))

# CHANGE: build X and Y from the cleaned data
X = dataframe1[features].values
Y = dataframe1[target].values


test_size = 0.30
seed = 15
X_train, X_test, Y_train, Y_test = model_selection.train_test_split(X, Y, test_size=test_size, random_state=seed)
# Fit the model on training set
model = LinearRegression()
model.fit(X_train, Y_train)


# save the model to disk
filename = 'finalized_model1.sav'
pickle.dump(model, open(filename, 'wb'))        # save the model file for reuse

loaded_model = pickle.load(open(filename, 'rb'))
result = loaded_model.score(X_test, Y_test)
print(result)

