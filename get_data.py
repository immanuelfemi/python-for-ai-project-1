# %%

import pandas as pd
import requests
import os
from datetime import datetime, timedelta
import matplotlib.pyplot as plt

today = datetime.now()
week_ago = today - timedelta(days=7)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"
response = requests.get(url)
data = response.json()
#print("data :", data)

daily_data = data["daily"]
#print(daily_data)

df = pd.DataFrame({
    "date": daily_data["time"],
    "max_temp": daily_data["temperature_2m_max"],
    "min_temp": daily_data["temperature_2m_min"]
})

df["date"] = pd.to_datetime(df["date"])

#print(df.head())

#----------------------------------------------------------------------

# create the plot 

# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['max_temp'], marker='o', label='Max Temp')
plt.plot(df['date'], df['min_temp'], marker='o', label='Min Temp')

# Add labels and title
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Paris Weather - Past 7 Days')
plt.legend()

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()

# Save the plot
plt.savefig('weather_chart.png')
plt.show()


#-------------------------------------------------------------------------

# create data path if does not exists

if not os.path.exists("data"):
    os.makedirs("data")

# save the data into csv in a data folder

df.to_csv("data\ibadan_temp.csv") 
print("data is saved in: data\ibadan_temp.csv")
























# %%
