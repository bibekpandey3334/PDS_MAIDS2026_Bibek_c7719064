import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Hours_Studied": [1,2,3,4,5,6,7,8,9,10],
    "Exam_Score": [40,42,50,55,60,65,70,75,85,90]
}

df = pd.DataFrame(data)

print(df)

X= df[["Hours_Studied"]]
# print(X)
y= df[["Exam_Score"]]
# print(y)


#Task 2 – Visualise the Data

plt.scatter(X, y)
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.title("Study Hours vs Exam Score")
plt.show()


#Task 4 – Split the Dataset
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#Task 5 – Train the Model
from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X_train, y_train)


#Task 6 – Make Predictions
predictions = model.predict(X_test)
print(predictions)

#Task 7 – Evaluate the Model
from sklearn.metrics import mean_squared_error, r2_score

mse = mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("Mean Squared Error:", mse)

print("R² Score:", r2)


#Task 8 – Visualise the Regression Line
plt.scatter(X, y)

plt.plot(X, model.predict(X), color="red")

plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.title("Study Hours vs Exam Score")
plt.show()


#Task 9 – Make a Prediction
model.predict([[7.5]])



#Challenge task
data1= {
    "Hours_Studied": [1,2,3,4,5,6,7,8,9,10],
    "Attendance": [100,98,90,70,60,55,40,45,20,10]
}

df1 = pd.DataFrame(data1)

print(df1)

X= df1[["Hours_Studied"]]
# print(X)
y= df1[["Attendance"]]
# print(y)


#Task 2 – Visualise the Data
import matplotlib.pyplot as plt

plt.scatter(X, y)
plt.xlabel("Hours Studied")
plt.ylabel("Attendance")
plt.title("Study Hours vs Attendance")
plt.show()


#Task 4 – Split the Dataset
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#Task 5 – Train the Model
from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(X_train, y_train)


#Task 6 – Make Predictions
predictions = model.predict(X_test)
print(predictions)

#Task 7 – Evaluate the Model
from sklearn.metrics import mean_squared_error, r2_score

mse = mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("Mean Squared Error:", mse)

print("R² Score:", r2)


#Task 8 – Visualise the Regression Line
plt.scatter(X, y)

plt.plot(X, model.predict(X), color="red")

plt.xlabel("Hours Studied")
plt.ylabel("Attendance")
plt.title("Study Hours vs Attendance")
plt.show()


#Task 9 – Make a Prediction
model.predict([[7.5]])
