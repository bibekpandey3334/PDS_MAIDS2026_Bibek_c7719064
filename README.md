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
* **`Project/`**: Containing project code and project datasets on financial Fraud Detection.
---

### Project
This  is the project folder about containing the financial fraud detection datasets and code for running this project.

### Overview

The project demonstrates to use the Machine Learning Techinques in predicting the fraud in mobile money transcations. Specially it focuses on how the transcations can be classified into fraud or genuine using Random Forest Classifier. Data preprocessing, classification, perfomance metrics and visulaization is used to demonstrate this project.

### Dataset Description

The dataset represents mobile money transactions, including the following transaction types:

- CASH-IN
- CASH-OUT
- DEBIT
- PAYMENT
- TRANSFER

The dataset contains information about transaction amounts, transaction types, account balances and fraud labels.

### Target Variable

- 0: Genuine transaction
- 1: Fraudulent transaction

### Project Methodology
The project contains following steps:
#### 1. Data Loading
#### 2. Exploratory Data Analysis
#### 3. Data Preprocessing
#### 4. Feature Selection
#### 5. Train-Test Split
#### 6. Model Training
#### 7. Model Evaluation
#### 8. Data Visualisation
#### 9.  Model Performance
#### 10. Build GUI using gradio




## Tech Stack & Libraries

* **Language:** Python 3
* **Data Manipulation & Analysis:** `numpy`, `pandas`
* **Visualization:** `matplotlib`, `seaborn`
* **Machine Learning & Serialization:** `scikit-learn`, `pickle`
* **Model Deployment / UI:** `gradio`

---

## Getting Started

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/bibekpandey3334/PDS_MAIDS2026_Bibek_c7719064.git]
   cd PDS_MAIDS2026_Bibek_c7719064

## Set up a virtual environment and install dependencies:
###  Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```
###  Add the Dataset

Place `Financial_Transactions.csv` in the project directory.

###  Run the Project

Open the Python code in PyCharm execute the cells.

## Author

**Bibek Pandey**

GitHub: [https://github.com/bibekpandey3334](https://github.com/bibekpandey3334)