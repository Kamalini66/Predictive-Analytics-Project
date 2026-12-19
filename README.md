# Retail Sales Prediction and Forecasting

## Project Overview
This project focuses on analyzing historical retail sales data and predicting future sales using Machine Learning.

The project uses the Online Retail II dataset to understand sales trends, clean historical data, visualize revenue patterns, and forecast future monthly sales.

## Objectives
- Analyze historical retail sales.
- Clean and preprocess the dataset.
- Visualize monthly sales trends.
- Build a sales prediction model using Linear Regression.
- Evaluate model performance.
- Forecast future sales for three months.
- Create an interactive Power BI dashboard.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Power BI
- Excel

## Project Structure
```text
Predictive_Analytics_Project/
│
├── dataset/
│   └── online_retail_II.xlsx
│
├── python_files/
│   ├── 01_dataset_inspection.py
│   ├── 02_data_cleaning.py
│   ├── 03_sales_visualization.py
│   ├── 04_sales_prediction.py
│   └── 05_model_evaluation.py
│
├── outputs/
│   ├── cleaned_retail_data.csv
│   ├── monthly_sales.csv
│   ├── historical_sales_trend.png
│   ├── future_sales_forecast.csv
│   ├── sales_forecast.png
│   ├── model_evaluation.csv
│   └── model_evaluation.png
│
├── dashboard/
│   └── Predictive_Analytics_Dashboard.pbix
│
└── README.md
```

## Methodology
1. Dataset inspection
2. Data cleaning and preprocessing
3. Monthly revenue calculation
4. Historical sales visualization
5. Linear Regression model development
6. Model evaluation using MAE, RMSE, and R²
7. Three-month sales forecasting
8. Power BI dashboard development

## Machine Learning Model
**Algorithm:** Linear Regression

The model uses historical monthly revenue data to predict future sales.

## Dashboard
An interactive Power BI dashboard presents:
- Historical Monthly Sales Trend
- Future 3-Month Sales Forecast
- Actual vs Predicted Revenue

## Dataset
Online Retail II dataset containing historical retail transaction records.

## Conclusion
This project demonstrates how historical retail data can be used for sales analysis, predictive modeling, and future revenue forecasting.