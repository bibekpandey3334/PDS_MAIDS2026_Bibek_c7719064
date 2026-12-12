# Programming for Data Science (MAIDS 2026)

**Author:** Bibek Pandey (`c7719064`)  
**Institution:** Leeds Beckett University  

This repository contains weekly practical exercises, data manipulation scripts, statistical analyses, and machine learning implementations project completed for the **Programming for Data Science** module.

---

## Repository Structure

### Weekly Practical Scripts

| Week | File | Topic & Key Concepts |
| :--- | :--- | :--- |
| **Week 1** | `Week1_codeQuality.py` | Python code quality standards and initial data exploration using built-in datasets. |
| **Week 2** | `Week2_partA_NumPY.py`<br>`Week2_partB.py` | Numerical computing, multi-dimensional arrays, and vectorized operations using **NumPy**. |
| **Week 3** | `Week3_PartA_Pandas.py`<br>`Week3_PartB.py` | DataFrames, data cleaning, indexing, filtering, and aggregation using **Pandas**. |
| **Week 4** | `Week_4.1_Measureof_Central_Tendency.py`<br>`week_4.2_MCT.py` | Descriptive statistics and calculating measures of central tendency (mean, median, mode). |
| **Week 6** | `week6.1_File_Handling_in_PY.py`<br>`Week6.2_Data_input_Output_in_PY.py` | Reading, writing, and managing external files and data input/output streams in Python. |
| **Week 7** | `week7.1_Data_preprocessing.py`<br>`Week7.2_Data_Visualization_in_PY.py` | Handling missing values, feature scaling/preprocessing, and visual exploratory analysis. |
| **Week 8** | `Week_8.1_Linear_Regression.py`<br>`week_8.2_Mini_Case_study.py` | Predictive modeling with Linear Regression and applying end-to-end ML workflows in a mini case study. |
| **Week 9** | `Week_9_Working_with_Pickle.py` | Machine learning model serialization and deserialization using `pickle`. |
| **Week 10** | `Week_10_Build_GUI_using_Gardio.py` | Building interactive web GUIs and deploying machine learning models using **Gradio**. |

### Folders

* **`File/`**: Supporting datasets and external data files used across weekly scripts.
* **`Documentation/Desktop/PDS/`**: Additional coursework documentation and reference files.
* **`Project/`**: Contatining Financial fraud Detection datasets and code.
---

### Project
This  is the project folder about containing the financial fraud detection datasets and code for running this project.

### Mobile Money Fraud Detection Using Machine Learning

### Overview

The project aim to how the machine learning techinques can be used for fraud detection system in mobile money transcations. Specially, it classifies whether the transcations is fraud or genuine using Random forest classifier.
Data preprocessing, classification techinques, performance metrics, and visulaisations are used for pratical solution to implement in this system.

### Dataset Description
The dataset include the following transcations type:
- CASH-IN
- CASH-OUT
- DEBIT
- PAYMENT
- TRANSFER

The dataset contains information about transaction amounts, transaction types, account balances and fraud labels.

### Dataset Information

| Description | Value |
|---|---|
| Dataset name | Financial_Transactions.csv |
| Total records | 24,192 |
| Total columns | 11 |
| Target variable | isFraud |
| Genuine transactions | 15,979 |
| Fraudulent transactions | 8,213 |

### Target Variable

- 0: Genuine transaction
- 1: Fraudulent transaction

---

### Tech Stack & Libraries

* **Language:** Python 3
* **Data Manipulation & Analysis:** `numpy`, `pandas`
* **Visualization:** `matplotlib`, `seaborn`
* **Machine Learning & Serialization:** `scikit-learn`, `pickle`
* **Model Deployment / UI:** `gradio`


### Project Methodology

The project follows these steps:

### 1. Data Loading

Load the financial transactions csv dataset using Pandas read_csv().

### 2. Exploratory Data Analysis

Explore the dataset to understand its structure, data types, missing values and the distribution of fraudulent and genuine transactions.

### 3. Data Preprocessing

- Handle missing values.
- Convert categorical variables using One-Hot Encoding.
- Remove unnecessary columns.
- Convert transaction type into numerical columns.

### 4. Feature Selection

The following features are selected for training:

- step
- type
- amount
- Amount Category

The target variable is `isFraud`.

### 5. Train-Test Split

The dataset is divided into:

- 80% training data
- 20% testing data

Stratified sampling is used to maintain the fraud and genuine transaction proportions in both sets.

### 6. Model Training

A Random Forest Classifier is trained to identify fraudulent transactions.

The model uses 200 decision trees and balanced class weights to help address differences in class distribution.

### 7. Model Evaluation

The model is evaluated using several performance metrics:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- PR-AUC

### Data Visualisation

The project includes the following charts:

1. **Fraud vs Genuine Transactions:** displays the distribution of fraudulent and genuine transactions.
2. **Confusion Matrix:** shows correct and incorrect model predictions.
3. **ROC Curve:** evaluates the model's ability to distinguish between fraud and genuine transactions.
4. **Precision-Recall Curve:** shows the relationship between precision and recall.
5. **Feature Importance:** identifies the most influential features used by the Random Forest model.

### Model Performance

The model's performance is evaluated using the following metrics:

| Metric | Purpose |
|---|---|
| Accuracy | Measures overall prediction correctness. |
| Precision | Measures how many predicted fraud cases are actually fraudulent. |
| Recall | Measures how many actual fraudulent transactions are detected. |
| F1-score | Balances precision and recall. |
| ROC-AUC | Measures the model's ability to distinguish between classes. |
| PR-AUC | Evaluates precision and recall across different classification thresholds. |

Recall is particularly important in fraud detection because missing fraudulent transactions can result in financial losses.

---

### Getting Started

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/bibekpandey3334/PDS_MAIDS2026_Bibek_c7719064.git]
   cd PDS_MAIDS2026_Bibek_c7719064

### Set up a virtual environment and install dependencies:
python -m venv venv
source venv/bin/activate  # On Windows Git Bash: source venv/Scripts/activate
pip install numpy pandas matplotlib seaborn scikit-learn gradio


### Conclusion

The machine learning approach has been used for fraud detection in this project with particular emphasis on employing a Random Forest Classifier to determine genuine or fraudulent mobile money transactions.
Several data preprocessing, classification techniques, performance metrics and visualisations were explored and implemented in order to tackle fraud in mobile money transactions.

## Author

**Bibek Pandey**

GitHub: [https://github.com/bibekpandey3334](https://github.com/bibekpandey3334)