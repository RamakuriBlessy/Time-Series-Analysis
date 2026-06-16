import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.datasets import get_rdataset
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.stattools import adfuller
from statsmodels.tsa.arima.model import ARIMA

data = get_rdataset("AirPassengers").data

data["time"] = pd.date_range(start="1949-01", periods=len(data), freq="M")
data.set_index("time", inplace=True)

ts = data["value"]

decomposition = seasonal_decompose(ts, model="multiplicative")
decomposition.plot()
plt.savefig("decomposition_plot.png")
plt.show()

result = adfuller(ts)

print("\nADF Statistic:", result[0])
print("p-value:", result[1])

if result[1] < 0.05:
    print("Time Series is Stationary")
else:
    print("Time Series is Non-Stationary")

model = ARIMA(ts, order=(2, 1, 2))
model_fit = model.fit()

forecast = model_fit.forecast(steps=12)

print("\n12-Month Forecast:")
print(forecast)

plt.figure(figsize=(10,5))
plt.plot(ts, label="Original Data")
plt.plot(forecast.index, forecast, label="Forecast")
plt.legend()
plt.savefig("forecast_plot.png")
plt.show()

with open("forecasting_report.txt", "w") as file:
    file.write("TIME SERIES FORECASTING REPORT\n")
    file.write("==============================\n\n")
    file.write(f"ADF Statistic: {result[0]}\n")
    file.write(f"P-Value: {result[1]}\n\n")
    file.write("Forecast Values:\n")
    file.write(str(forecast))

print("\nForecasting Report Saved Successfully.")