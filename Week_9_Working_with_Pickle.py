# Save Model Using Pickle
from statistics import LinearRegression

import pandas as pd
from sklearn import model_selection
from sklearn.linear_model import LogisticRegression
from sklearn.linear_model import LinearRegression
import pickle
# dataframe = pd.read_csv('File/diabetes.csv')
#
# array = dataframe.values
# X = array[:,0:8]
# Y = array[:,8]
# test_size = 0.33
# seed = 7
# X_train, X_test, Y_train, Y_test = model_selection.train_test_split(X, Y, test_size=test_size, random_state=seed)
# # Fit the model on training set
# model = LogisticRegression(solver='lbfgs', max_iter=1000)
# model.fit(X_train, Y_train)
#
#
# # save the model to disk
# filename = 'finalized_model.sav'
# pickle.dump(model, open(filename, 'wb'))        # save the model file for reuse
#
# loaded_model = pickle.load(open(filename, 'rb'))
# result = loaded_model.score(X_test, Y_test)
# print(result)


#Exercise Task 2
dataframe = pd.read_csv('File/AirQualityUCI.csv')

array = dataframe.values
X = array[:,2:10]
Y = array[:,10]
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

