# 🏃‍♂️ Running Performance Predictor

A Machine Learning web application built with Streamlit to predict a runner's pace based on various physiological and environmental metrics.

## 📌 Project Overview
Predicting running pace accurately helps athletes and coaches optimize training plans and race strategies. This application utilizes a **Random Forest Regressor** model to estimate a runner's pace by analyzing key features such as:
- **Distance**
- **Heart Rate**
- **Elevation**

## 📂 Project Structure
```text
RunningPerform/
├── data/
│   ├── raw-data-kaggle.csv      # Original raw dataset from Kaggle
│   └── raw-data-cleaned.csv     # Cleaned and preprocessed dataset
├── Visualization/
│   ├── Heatmap.png              # Correlation heatmap
│   ├── Scatterplot.png          # Data distribution scatterplot
│   └── Boxplot.png              # Outlier detection boxplot
├── DataCleansing.py             # Script for handling missing values and data formatting
├── dataVisualization.py         # Script for generating EDA charts
├── app.py                       # Main Streamlit application
└── README.md                    # Project documentation
