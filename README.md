Energy Consumption Forecasting using Machine Learning and SARIMA

📌 Project Overview

Energy consumption forecasting is a critical problem in modern smart-grid systems and energy management infrastructure. Accurate forecasting helps utility providers optimize power generation, reduce operational costs, improve load balancing, and prevent energy wastage.

This project focuses on forecasting hourly energy consumption using both:

Machine Learning approaches
Classical Statistical Time-Series forecasting methods

The project explores how temporal patterns, seasonality, autocorrelation, and rolling statistical behavior influence forecasting performance.

Three major forecasting models were implemented and compared:

Random Forest Regressor
XGBoost Regressor
SARIMA (Seasonal ARIMA)

The project also incorporates advanced forecasting practices such as:

Time-series aware cross-validation
Lag feature engineering
Rolling window statistics
Hyperparameter tuning
Leakage prevention techniques

The final objective was to compare statistical forecasting methods against machine learning approaches for smart-grid energy demand prediction.

📊 Dataset

The dataset used in this project is the PJM Hourly Energy Consumption Dataset, which contains historical hourly electricity usage measurements collected from different regions operated by PJM Interconnection.

Dataset Characteristics
Hourly energy consumption data
Multiple years of historical observations
Time-indexed smart-grid data
Strong seasonal and cyclical behavior
Dataset Source

Dataset obtained from Kaggle:

PJM Hourly Energy Consumption Dataset

⚙️ Feature Engineering

Feature engineering played a major role in improving forecasting performance.

The following categories of features were engineered:

⏳ Time-Based Features

Extracted directly from datetime information:

Hour of day
Day of week
Month
Year

These features help the model learn:

Daily seasonality
Weekly consumption patterns
Monthly and yearly trends
🔁 Lag Features

Lag features capture historical memory in time-series data.

Implemented lag features:

lag_1_hour
lag_24_hour
lag_168_hour

These represent:

Previous hour demand
Same hour previous day
Same hour previous week

Lag features help models learn temporal dependencies and autocorrelation structures.

📈 Rolling Window Features

Rolling statistical features were added to capture local trends and volatility behavior.

Implemented rolling features:

Rolling 24-hour mean
Rolling 24-hour standard deviation
Rolling 168-hour mean
Rolling 168-hour standard deviation

These features help the models understand:

Short-term trend behavior
Local demand smoothing
Volatility fluctuations
🤖 Models Used
1️⃣ Random Forest Regressor

Random Forest was used as the first machine learning baseline model.

Advantages
Handles nonlinear relationships
Robust against overfitting
Works well with tabular forecasting features
Easy feature importance interpretation

The model performed strongly due to the highly autocorrelated nature of energy consumption data.

2️⃣ XGBoost Regressor

XGBoost was used as the primary optimized machine learning forecasting model.

Advantages
Gradient boosting architecture
Handles complex nonlinear interactions
Excellent performance on structured/tabular data
Strong regularization capabilities

Hyperparameter tuning using GridSearchCV and TimeSeriesSplit significantly improved forecasting accuracy.

XGBoost achieved the best overall performance among all tested models.

3️⃣ SARIMA (Seasonal ARIMA)

SARIMA was implemented as the classical statistical forecasting baseline.

Model structure used:

SARIMA(1,0,0)(1,0,0,24)

Purpose

SARIMA models:

Temporal autocorrelation
Seasonality
Repeating cyclical structures

without explicit feature engineering.

Observations

SARIMA successfully captured daily seasonal patterns but underperformed compared to machine learning models due to:

Linear modeling assumptions
Limited nonlinear learning capability
Difficulty modeling complex fluctuations
🧪 Validation Strategy

A proper forecasting validation strategy was implemented to avoid temporal leakage.

🚨 Why Standard Cross-Validation Fails

Traditional random train-test splitting causes:

Future information leakage
Unrealistic forecasting evaluation
Artificially inflated performance

This is especially problematic in time-series forecasting.

✅ TimeSeriesSplit Validation

The project used:

TimeSeriesSplit

which implements:

Expanding Window Validation

This approach preserves chronological order during evaluation.

Example Workflow
Fold	Training Data	Testing Data
1	Past data	Future window
2	Larger past data	Next future window
3	Expanded history	Subsequent future window

This strategy better simulates real-world forecasting systems.

🔒 Leakage Prevention

Several precautions were implemented to prevent temporal leakage:

Chronological train-test splitting
Shift operations before rolling calculations
Time-series aware cross-validation
Frequency alignment and duplicate timestamp handling
📉 Model Performance Comparison
Model	MAE	RMSE	R² Score
Random Forest	297.49	411.73	0.9960
Tuned XGBoost	272.53	Best Overall	Best Overall
SARIMA	492.74	699.76	0.9897
📊 Key Findings
XGBoost achieved the best forecasting performance after hyperparameter tuning.
Random Forest performed strongly due to dominant short-term autocorrelation.
SARIMA successfully modeled seasonality but struggled with nonlinear dynamics.
Rolling window features improved overall forecasting accuracy.
Lag features were the most influential predictors.
📈 Visualizations

The project includes multiple forecasting visualizations and analysis plots:

Energy consumption over time
Hourly seasonality analysis
Actual vs predicted forecasting plots
Feature importance analysis
SARIMA forecasting curves
Model comparison charts

Visualizations help interpret temporal behavior and model performance.

🛠️ Tech Stack
Programming Language
Python
Libraries Used
Data Processing
Pandas
NumPy
Visualization
Matplotlib
Seaborn
Machine Learning
Scikit-learn
XGBoost
Statistical Forecasting
Statsmodels
Development Environment
Jupyter Notebook
Anaconda
🚀 Future Improvements

Several extensions can further improve the project:

🔮 Deep Learning Forecasting

Implement advanced sequence models:

LSTM
GRU
Transformer-based forecasting
📡 Real-Time Forecasting

Build real-time prediction pipelines using streaming smart-grid data.

🌦️ External Feature Integration

Include external variables such as:

Weather conditions
Holidays
Temperature
Economic indicators
📊 Interactive Dashboard

Develop a Streamlit dashboard for:

Live forecasting
Visualization
Model comparison
User interaction
⚡ Advanced Forecasting Models

Explore:

Facebook Prophet
LightGBM
CatBoost
Hybrid SARIMA + ML models
📌 Conclusion

This project demonstrates a complete end-to-end energy forecasting pipeline using both machine learning and statistical forecasting approaches.

The study highlights the importance of:

Temporal feature engineering
Forecasting-aware validation
Hyperparameter optimization
Model comparison methodologies

The results show that machine learning models, particularly tuned XGBoost, outperform classical statistical approaches for complex smart-grid energy forecasting tasks due to their ability to capture nonlinear temporal dynamics and feature interactions.