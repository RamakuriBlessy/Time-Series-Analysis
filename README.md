# Task 14: Time Series Analysis

## Objective

The objective of this project is to analyze temporal data trends, identify seasonality and trends, test stationarity, and perform forecasting using ARIMA.

---

## Tools Used

* Python
* Pandas
* Statsmodels
* Matplotlib

---

## Dataset

AirPassengers Dataset

The dataset contains monthly airline passenger counts from 1949 to 1960.

---

## Techniques Implemented

### Time Series Decomposition

Decomposes the series into:

* Trend
* Seasonality
* Residual Components

### Stationarity Testing

Performed using the Augmented Dickey-Fuller (ADF) Test.

### Forecasting

Implemented using the ARIMA model.

---

## Workflow

1. Load AirPassengers Dataset
2. Perform Time Series Decomposition
3. Conduct ADF Test
4. Train ARIMA Model
5. Generate Future Forecasts
6. Save Forecasting Report

---

## Output

* Decomposition Plot
* ADF Test Results
* Forecast Plot
* Forecasting Report

Generated Files:

* decomposition_plot.png
* forecast_plot.png
* forecasting_report.txt

---

## Deliverables

### Decomposition Plot

Visual representation of trend, seasonality, and residuals.

### Forecasting Report

Contains stationarity test results and forecasted values.

---

## Final Outcome

Successfully analyzed and forecasted airline passenger trends using ARIMA. The project demonstrated trend analysis, seasonality detection, stationarity testing, and future prediction of time series data.

---

## Interview Questions

### What is Time Series Analysis?

Analysis of data collected over time to identify patterns and trends.

### What is Stationarity?

A stationary series has constant mean and variance over time.

### What is the ADF Test?

A statistical test used to determine whether a time series is stationary.

### What are ARIMA Components?

AR (Auto Regression), I (Integrated), and MA (Moving Average).

### Why is Stationarity Important?

Most forecasting models require stationary data for accurate predictions.

### What is Seasonality?

Repeating patterns occurring at regular time intervals.

### What is Trend?

Long-term upward or downward movement in data.

### What is Forecasting?

Predicting future values based on historical observations.
