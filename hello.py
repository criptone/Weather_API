import requests
from datetime import datetime, timedelta

today = datetime.now()
week_ago = today - timedelta(days = 7)
print(week_ago)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"
response = requests.get(url)
data = response.json()
print(data)
import pandas as pd
daily_data = data['daily']
df = pd.DataFrame({
    'date': daily_data['time'],
    'max_temp': daily_data['temperature_2m_max'],
    'min_temp': daily_data['temperature_2m_min']
})
df['date'] = pd.to_datetime(df['date'])
print(df)
import matplotlib.pyplot as plt
import matplotlib.pyplot as plt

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

import os

# Create data folder if it doesn't exist
if not os.path.exists('data'):
    os.makedirs('data')

# Save to CSV
df.to_csv('data/paris_weather.csv', index=False)
print("Data saved to data/paris_weather.csv")

"""
# Download a web page
response = requests.get("https://api.github.com")
print(response.status_code)  # Should print 200 

print("Hello world")
print("Interactive python test")

name = "Python Learner"
print(f"hello {name}")

numbers = [1,2,3,4,5]
print(f"numbers : {numbers}")

total = sum(numbers)
print(f"total : {total}")

message = "hello"
print (message + "world")
message = message.upper()
print(message)

print(type(40)) 
print(type(message))
print(type(3.14))
print(type(36500000000000000000000E-1000))
print(type(-50))
print(type(10*3))
print(type(6/3))
print(type(10/3))
print(type(10//3))
print(10/3)
print(10//3)
print(10%3)
print(10**3)
print(type(True))


print(len("Aruna Prabhath"))

A = 10
B = 9
print(A<B)


star = "*"
print(star * 10)

for i in range(5):
    print(i)

count= 0

while count<100:

    print(count)
    count = count+1

coordinates = 10, 20
print(type(coordinates))
new_tuple = (1, coordinates[0])
print(new_tuple)
temp = list(coordinates)
print(type(temp))
temp[0] = 11
print(temp)
coordinates = tuple(temp)
print(type(coordinates))"""